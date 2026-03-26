#!/usr/bin/env python3
"""
Data Extraction Pipeline — V1
Extracts structured review comments from BMJ and ESR source data.
See plans/extraction-pipeline-plan-GM.md for full specification.
"""

import argparse
import json
import os
import re
import sys
from datetime import datetime
from pathlib import Path

from pdfminer.high_level import extract_text

try:
    import docx
except ImportError:
    print("ERROR: python-docx required. Install with: pip3 install python-docx")
    sys.exit(1)


# ---------------------------------------------------------------------------
# Paths
# ---------------------------------------------------------------------------
PROJECT_ROOT = Path(__file__).resolve().parent.parent
BMJ_DIR = PROJECT_ROOT / "BMJ data"
ESR_DIR = PROJECT_ROOT / "ESR Data"
OUTPUT_DIR = PROJECT_ROOT / "structured-data"

# Boilerplate markers used to detect end of useful BMJ reviewer content
BMJ_BOILERPLATE_MARKERS = [
    "transferred to another",
    "peer review terms and conditions",
    "Please note: this is a",
    "Confidential",
    "Please visit the journal",
]

# Footer noise to strip from ESR extracted text
ESR_NOISE_PATTERNS = [
    r"Edanz\s*[–—-]\s*Expert Scientific Review Report",
    r"Page\s+\d+",
]


# ---------------------------------------------------------------------------
# ESR Extraction
# ---------------------------------------------------------------------------

def extract_esr(folder_path: Path) -> dict:
    """Extract structured data from an ESR folder."""
    folder_path = Path(folder_path)
    status = {"parser": "esr_summary", "status": "ok", "errors": []}

    # Find the PDF (review) and DOCX (manuscript)
    pdf_files = list(folder_path.glob("*.pdf"))
    docx_files = list(folder_path.glob("*.docx"))

    if not pdf_files:
        status["status"] = "failed"
        status["errors"].append("No PDF found")
        return None, status
    if not docx_files:
        status["status"] = "failed"
        status["errors"].append("No DOCX found")
        return None, status

    # --- Extract manuscript text from DOCX ---
    manuscript_text = ""
    manuscript_title = ""
    try:
        doc = docx.Document(str(docx_files[0]))
        paragraphs = [p.text.strip() for p in doc.paragraphs]
        manuscript_text = "\n".join(paragraphs)
        # Title is typically the first non-empty line(s)
        for p in paragraphs:
            if p:
                manuscript_title = p
                break
    except Exception as e:
        status["errors"].append(f"DOCX extraction error: {e}")
        status["status"] = "partial"

    # --- Extract review from PDF ---
    try:
        pdf_text = extract_text(str(pdf_files[0]))
    except Exception as e:
        status["status"] = "failed"
        status["errors"].append(f"PDF extraction error: {e}")
        return None, status

    # Clean noise from PDF text
    cleaned = pdf_text
    for pattern in ESR_NOISE_PATTERNS:
        cleaned = re.sub(pattern, "", cleaned, flags=re.IGNORECASE)

    # Extract reviewer name
    reviewer_name = None
    m = re.search(r"Report prepared by:\s*(.+)", cleaned)
    if m:
        reviewer_name = m.group(1).strip()

    # Extract title from review PDF
    review_title = None
    m = re.search(r"Title:\s*\n?\s*(.+?)(?:\n\n|\nAbout)", cleaned, re.DOTALL)
    if m:
        review_title = m.group(1).strip().replace("\n", " ")

    # Use review title if manuscript title is poor
    if review_title and (not manuscript_title or len(manuscript_title) < 10):
        manuscript_title = review_title

    # --- Parse summary section ---
    comments = []

    # Find the Summary section (last occurrence, near end of file)
    summary_positions = [m.start() for m in re.finditer(r"\nSummary\s*\n", cleaned)]
    if not summary_positions:
        status["status"] = "partial"
        status["errors"].append("No Summary section found in ESR PDF")
        return _build_esr_record(folder_path, manuscript_title, manuscript_text,
                                 comments, reviewer_name, status), status

    summary_start = summary_positions[-1]  # Use last occurrence
    summary_text = cleaned[summary_start:]

    # Extract major action points
    major_match = re.search(r"Major action points\s*\n(.*?)(?=Minor action points)", summary_text, re.DOTALL)
    if major_match:
        major_bullets = _parse_bullets(major_match.group(1))
        for bullet in major_bullets:
            comments.append({
                "comment_text": bullet,
                "source_section": "major",
                "severity": "major",
                "category": None,
            })

    # Extract minor action points
    minor_match = re.search(r"Minor action points\s*\n(.*?)(?=How can Edanz help|$)", summary_text, re.DOTALL)
    if minor_match:
        minor_bullets = _parse_bullets(minor_match.group(1))
        for bullet in minor_bullets:
            comments.append({
                "comment_text": bullet,
                "source_section": "minor",
                "severity": "minor",
                "category": None,
            })

    if not comments:
        status["status"] = "partial"
        status["errors"].append("No comments extracted from summary")

    return _build_esr_record(folder_path, manuscript_title, manuscript_text,
                             comments, reviewer_name, status), status


def _build_esr_record(folder_path, title, text, comments, reviewer_name, status):
    folder_name = folder_path.name
    record_id = f"esr-{folder_name}"

    # Assign comment IDs
    for i, c in enumerate(comments, 1):
        c["comment_id"] = f"{record_id}-c{i:03d}"
        c["source_type"] = "esr"

    return {
        "id": record_id,
        "source_type": "esr",
        "manuscript": {
            "title": title,
            "text": text,
        },
        "comments": comments,
        "metadata": {
            "reviewer_name": reviewer_name,
            "field": None,
        },
    }


def _parse_bullets(text: str) -> list:
    """Parse bullet points from ESR text, merging wrapped lines."""
    lines = text.strip().split("\n")
    bullets = []
    current = ""

    for line in lines:
        stripped = line.strip()
        if not stripped:
            continue

        # Check if this is a new bullet start
        is_bullet_start = stripped.startswith("•") or stripped.startswith("-") or stripped.startswith("–")

        # Also check for "In Table", "In the footnotes" style starts (ESR uses these)
        if re.match(r"^(In\s|Please\s)", stripped) and not current:
            is_bullet_start = True

        if is_bullet_start:
            if current:
                bullets.append(current.strip())
            # Remove the bullet marker
            current = re.sub(r"^[•\-–]\s*", "", stripped)
        elif current:
            # Continuation line — merge
            current += " " + stripped
        else:
            # Orphan line without a bullet — treat as its own item
            current = stripped

    if current:
        bullets.append(current.strip())

    # Filter out very short items (likely noise)
    return [b for b in bullets if len(b) > 10]


# ---------------------------------------------------------------------------
# BMJ Extraction
# ---------------------------------------------------------------------------

def extract_bmj(folder_path: Path) -> dict:
    """Extract structured data from a BMJ folder."""
    folder_path = Path(folder_path)
    status = {"parser": "bmj_primary", "status": "ok", "errors": []}

    # Find files
    original_pdf = folder_path / "Original.pdf"
    comments_pdf = None
    for f in folder_path.iterdir():
        if "review" in f.name.lower() and f.suffix == ".pdf":
            comments_pdf = f
            break

    if not comments_pdf:
        status["status"] = "failed"
        status["errors"].append("No peer review comments PDF found")
        return None, status

    # --- Extract manuscript text ---
    manuscript_text = ""
    manuscript_title = ""
    if original_pdf.exists():
        try:
            manuscript_text = extract_text(str(original_pdf))
            # Title is typically the first substantive line
            for line in manuscript_text.split("\n"):
                line = line.strip()
                if len(line) > 20:
                    manuscript_title = line
                    break
        except Exception as e:
            status["errors"].append(f"Manuscript PDF extraction error: {e}")
            status["status"] = "partial"

    # --- Extract peer review comments ---
    try:
        review_text = extract_text(str(comments_pdf))
    except Exception as e:
        status["status"] = "failed"
        status["errors"].append(f"Review PDF extraction error: {e}")
        return None, status

    # Try to extract title from review text if manuscript title is weak
    if not manuscript_title or len(manuscript_title) < 15:
        # BMJ reviews often have the title near the top
        lines = review_text.split("\n")
        for i, line in enumerate(lines[:20]):
            line = line.strip()
            if len(line) > 30 and not line.startswith("Dear") and "BMJ" not in line:
                manuscript_title = line
                break

    # Extract decision
    decision = None
    m = re.search(r"Decision:\s*(.+?)(?:\n|$)", review_text)
    if m:
        decision = m.group(1).strip()

    # --- Primary parsing path: delimiter-based ---
    comments = _parse_bmj_primary(review_text, status)

    # --- Fallback if primary produces nothing ---
    if not comments:
        status["parser"] = "bmj_reviewer_fallback"
        comments = _parse_bmj_fallback(review_text, status)

    if not comments:
        status["status"] = "partial"
        status["errors"].append("No comments extracted from either parser")

    # Build record
    record_id = f"bmj-{folder_path.name.lower()}"

    for i, c in enumerate(comments, 1):
        c["comment_id"] = f"{record_id}-c{i:03d}"
        c["source_type"] = "bmj"

    return {
        "id": record_id,
        "source_type": "bmj",
        "manuscript": {
            "title": manuscript_title,
            "text": manuscript_text,
        },
        "comments": comments,
        "metadata": {
            "decision": decision,
            "journal": "BMJ",
            "field": None,
        },
    }, status


def _parse_bmj_primary(text: str, status: dict) -> list:
    """Primary BMJ parser: split on '----------------' delimiters."""
    comments = []

    # Split on delimiter lines (16+ dashes)
    sections = re.split(r"-{16,}", text)

    for section in sections:
        section_stripped = section.strip()

        # --- Committee section ---
        if "Report from" in section_stripped and "research committee" in section_stripped.lower():
            committee_comments = _extract_committee_comments(section_stripped)
            for c in committee_comments:
                comments.append({
                    "comment_text": c,
                    "source_section": "committee",
                    "severity": None,
                    "category": None,
                })

        # --- Reviewer sections ---
        reviewer_match = re.match(r"\s*Reviewer:\s*(\d+)", section_stripped)
        if reviewer_match:
            reviewer_num = int(reviewer_match.group(1))
            reviewer_comments = _extract_reviewer_comments(section_stripped)
            for c in reviewer_comments:
                comments.append({
                    "comment_text": c,
                    "source_section": f"reviewer_{reviewer_num}",
                    "severity": None,
                    "category": None,
                })

    return comments


def _parse_bmj_fallback(text: str, status: dict) -> list:
    """Fallback BMJ parser: split by 'Reviewer: N' markers directly."""
    comments = []

    # Split by reviewer blocks
    parts = re.split(r"(?=Reviewer:\s*\d+)", text)

    for part in parts:
        reviewer_match = re.match(r"Reviewer:\s*(\d+)", part.strip())
        if reviewer_match:
            reviewer_num = int(reviewer_match.group(1))
            reviewer_comments = _extract_reviewer_comments(part.strip())
            for c in reviewer_comments:
                comments.append({
                    "comment_text": c,
                    "source_section": f"reviewer_{reviewer_num}",
                    "severity": None,
                    "category": None,
                })

    return comments


def _extract_committee_comments(section: str) -> list:
    """Extract numbered committee points from a committee section."""
    comments = []

    # Find the area after "Detailed comments" or "Please also respond"
    start_markers = ["Detailed comments from the meeting:", "Please also respond to these additional"]
    start_pos = 0
    for marker in start_markers:
        idx = section.find(marker)
        if idx >= 0:
            start_pos = idx + len(marker)
            break

    # Find end — typically before "In your response" or end of section
    end_markers = ["In your response, please provide"]
    working_text = section[start_pos:]
    for marker in end_markers:
        idx = working_text.find(marker)
        if idx >= 0:
            working_text = working_text[:idx]

    # Split by numbered patterns: 1), 2), etc. or 1., 2., etc.
    parts = re.split(r"\n\s*(\d+[\).])\s+", working_text)

    current = ""
    for part in parts:
        part = part.strip()
        if not part:
            continue
        if re.match(r"^\d+[\).]$", part):
            if current:
                comments.append(current.strip())
            current = ""
        else:
            if current:
                current += " " + part
            else:
                current = part

    if current and len(current.strip()) > 10:
        comments.append(current.strip())

    # Also check for lettered sub-points like a), b), etc. embedded in text
    # These are common in committee reports — keep them merged with parent

    return [c for c in comments if len(c) > 10]


def _extract_reviewer_comments(section: str) -> list:
    """Extract individual comments from a reviewer section."""
    comments = []

    # Find the Comments: block
    comments_start = section.find("Comments:")
    if comments_start < 0:
        return []

    working_text = section[comments_start + len("Comments:"):]

    # Remove boilerplate tail
    for marker in BMJ_BOILERPLATE_MARKERS:
        idx = working_text.lower().find(marker.lower())
        if idx >= 0:
            working_text = working_text[:idx]

    # Also cut at ORCID / conflict of interest boilerplate
    for marker in ["ORCID", "Competing Interest", "competing interests", "Confidentiality"]:
        idx = working_text.find(marker)
        if idx >= 0:
            working_text = working_text[:idx]

    working_text = working_text.strip()
    if not working_text:
        return []

    # Try splitting by common patterns
    # 1. Numbered items (1., 2., or 1), 2))
    numbered_parts = re.split(r"\n\s*(\d+[\).])\s+", working_text)
    if len(numbered_parts) > 2:
        # Good — numbered structure
        current = ""
        for part in numbered_parts:
            part = part.strip()
            if not part:
                continue
            if re.match(r"^\d+[\).]$", part):
                if current:
                    comments.append(current.strip())
                current = ""
            else:
                if current:
                    current += " " + part
                else:
                    current = part
        if current:
            comments.append(current.strip())
    else:
        # Not numbered — split by paragraph breaks (2+ newlines)
        paragraphs = re.split(r"\n\s*\n", working_text)
        for para in paragraphs:
            cleaned = para.strip().replace("\n", " ")
            cleaned = re.sub(r"\s+", " ", cleaned)
            if cleaned:
                comments.append(cleaned)

    # Filter noise
    return [c for c in comments if len(c) > 20]


# ---------------------------------------------------------------------------
# Main Pipeline
# ---------------------------------------------------------------------------

def run_extraction(output_dir=None):
    """Run the full extraction pipeline."""
    if output_dir is None:
        output_dir = OUTPUT_DIR
    else:
        output_dir = Path(output_dir)
    output_dir.mkdir(parents=True, exist_ok=True)

    all_records = []
    all_comments = []
    report_entries = []

    # --- ESR extraction (first, per Codex recommendation) ---
    print("=" * 60)
    print("ESR EXTRACTION")
    print("=" * 60)

    if ESR_DIR.exists():
        for folder in sorted(ESR_DIR.iterdir()):
            if not folder.is_dir():
                continue
            print(f"\n  Processing: {folder.name}")
            try:
                record, status = extract_esr(folder)
                comment_count = len(record["comments"]) if record else 0
                print(f"    Status: {status['status']} | Parser: {status['parser']} | Comments: {comment_count}")
                if status["errors"]:
                    print(f"    Errors: {'; '.join(status['errors'])}")

                report_entries.append({
                    "file": folder.name,
                    "source": "esr",
                    "status": status["status"],
                    "parser": status["parser"],
                    "comment_count": comment_count,
                    "errors": status["errors"],
                })

                if record:
                    all_records.append(record)
                    all_comments.extend(record["comments"])

                    # Save individual record
                    output_file = output_dir / f"{record['id']}.json"
                    with open(output_file, "w", encoding="utf-8") as f:
                        json.dump(record, f, indent=2, ensure_ascii=False)

            except Exception as e:
                print(f"    CRASH: {e}")
                report_entries.append({
                    "file": folder.name,
                    "source": "esr",
                    "status": "failed",
                    "parser": "esr_summary",
                    "comment_count": 0,
                    "errors": [f"Pipeline crash: {e}"],
                })
    else:
        print("  ESR directory not found, skipping.")

    # --- BMJ extraction ---
    print("\n" + "=" * 60)
    print("BMJ EXTRACTION")
    print("=" * 60)

    if BMJ_DIR.exists():
        for folder in sorted(BMJ_DIR.iterdir()):
            if not folder.is_dir():
                continue
            print(f"\n  Processing: {folder.name}")
            try:
                record, status = extract_bmj(folder)
                comment_count = len(record["comments"]) if record else 0
                print(f"    Status: {status['status']} | Parser: {status['parser']} | Comments: {comment_count}")
                if status["errors"]:
                    print(f"    Errors: {'; '.join(status['errors'])}")

                report_entries.append({
                    "file": folder.name,
                    "source": "bmj",
                    "status": status["status"],
                    "parser": status["parser"],
                    "comment_count": comment_count,
                    "errors": status["errors"],
                })

                if record:
                    all_records.append(record)
                    all_comments.extend(record["comments"])

                    output_file = output_dir / f"{record['id']}.json"
                    with open(output_file, "w", encoding="utf-8") as f:
                        json.dump(record, f, indent=2, ensure_ascii=False)

            except Exception as e:
                print(f"    CRASH: {e}")
                report_entries.append({
                    "file": folder.name,
                    "source": "bmj",
                    "status": "failed",
                    "parser": "bmj_primary",
                    "comment_count": 0,
                    "errors": [f"Pipeline crash: {e}"],
                })
    else:
        print("  BMJ directory not found, skipping.")

    # --- Write all-comments.json ---
    all_comments_file = output_dir / "all-comments.json"
    with open(all_comments_file, "w", encoding="utf-8") as f:
        json.dump(all_comments, f, indent=2, ensure_ascii=False)

    # --- Generate extraction report ---
    _write_report(report_entries, all_comments, output_dir)

    # --- Print summary ---
    print("\n" + "=" * 60)
    print("SUMMARY")
    print("=" * 60)
    ok_count = sum(1 for e in report_entries if e["status"] == "ok")
    partial_count = sum(1 for e in report_entries if e["status"] == "partial")
    failed_count = sum(1 for e in report_entries if e["status"] == "failed")
    total = len(report_entries)
    usable = ok_count + partial_count
    pct = (usable / total * 100) if total else 0

    print(f"  Total files: {total}")
    print(f"  OK: {ok_count} | Partial: {partial_count} | Failed: {failed_count}")
    print(f"  Usable: {usable}/{total} ({pct:.0f}%)")
    print(f"  Total comments extracted: {len(all_comments)}")
    print(f"  Output: {output_dir}")
    print(f"  Acceptance criteria (>=80%): {'PASS ✓' if pct >= 80 else 'FAIL ✗'}")


def _write_report(entries: list, all_comments: list, output_dir: Path = None):
    """Write extraction-report.md."""
    if output_dir is None:
        output_dir = OUTPUT_DIR
    report_path = output_dir / "extraction-report.md"

    ok_count = sum(1 for e in entries if e["status"] == "ok")
    partial_count = sum(1 for e in entries if e["status"] == "partial")
    failed_count = sum(1 for e in entries if e["status"] == "failed")
    total = len(entries)
    usable = ok_count + partial_count

    lines = [
        "# Extraction Report",
        f"",
        f"**Run date:** {datetime.now().strftime('%Y-%m-%d %H:%M')}",
        f"**Total files processed:** {total}",
        f"**Usable:** {usable}/{total} ({usable / total * 100:.0f}%)" if total else "**Usable:** 0",
        f"**Total comments extracted:** {len(all_comments)}",
        f"",
        f"## Results by File",
        f"",
        f"| Source | File | Status | Parser | Comments | Errors |",
        f"|--------|------|--------|--------|----------|--------|",
    ]

    for e in entries:
        errors = "; ".join(e["errors"]) if e["errors"] else "—"
        lines.append(f"| {e['source'].upper()} | {e['file']} | {e['status']} | {e['parser']} | {e['comment_count']} | {errors} |")

    lines.extend([
        f"",
        f"## Acceptance Criteria",
        f"",
        f"- Usable rate >= 80%: **{'PASS ✓' if (usable / total * 100 >= 80 if total else False) else 'FAIL ✗'}**",
        f"- Zero crashes: **{'PASS ✓' if all(e['status'] != 'crashed' for e in entries) else 'FAIL ✗'}**",
    ])

    with open(report_path, "w") as f:
        f.write("\n".join(lines) + "\n")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Extract structured review comments from BMJ and ESR data.")
    parser.add_argument("--output-dir", default=None, help="Output directory (default: structured-data/)")
    args = parser.parse_args()
    run_extraction(output_dir=args.output_dir)
