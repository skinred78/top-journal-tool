#!/usr/bin/env python3
"""
Subset Selection Script — V2
Selects top files from full extraction, excluding V1 duplicates,
and assembles unlabeled comments for the labeling pipeline.
"""

import json
import shutil
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
FULL_EXTRACTION_DIR = PROJECT_ROOT / "structured-data" / "full-extraction"
V1_SUBSET_DIR = PROJECT_ROOT / "structured-data" / "subset"
V2_SUBSET_DIR = PROJECT_ROOT / "structured-data" / "subset-v2"

# How many to pick from each source
TARGET_BMJ = 25
TARGET_ESR = 25


def load_v1_ids() -> set:
    """Get IDs of files already in V1 subset."""
    ids = set()
    for f in V1_SUBSET_DIR.glob("*.json"):
        if f.name in ("subset-comments.json", "labeled-comments.json"):
            continue
        with open(f, encoding="utf-8") as fh:
            data = json.load(fh)
            if "id" in data:
                ids.add(data["id"])
    return ids


def run_selection():
    if not FULL_EXTRACTION_DIR.exists():
        print(f"ERROR: Full extraction directory not found: {FULL_EXTRACTION_DIR}")
        print("Run: python3 scripts/extract.py --output-dir structured-data/full-extraction/")
        return

    v1_ids = load_v1_ids()
    print(f"V1 subset IDs to exclude: {len(v1_ids)}")

    # Load all extracted records
    bmj_records = []
    esr_records = []

    for f in sorted(FULL_EXTRACTION_DIR.glob("*.json")):
        if f.name == "all-comments.json":
            continue
        with open(f, encoding="utf-8") as fh:
            record = json.load(fh)

        # Skip V1 duplicates
        if record.get("id") in v1_ids:
            continue

        # Skip failed/empty records
        comments = record.get("comments", [])
        if not comments:
            continue

        source = record.get("source_type", "")
        if source == "bmj":
            bmj_records.append((f, record, len(comments)))
        elif source == "esr":
            esr_records.append((f, record, len(comments)))

    # Sort by comment count descending
    bmj_records.sort(key=lambda x: x[2], reverse=True)
    esr_records.sort(key=lambda x: x[2], reverse=True)

    selected_bmj = bmj_records[:TARGET_BMJ]
    selected_esr = esr_records[:TARGET_ESR]

    print(f"\nAvailable (after excluding V1): BMJ={len(bmj_records)}, ESR={len(esr_records)}")
    print(f"Selected: BMJ={len(selected_bmj)}, ESR={len(selected_esr)}")

    # Create output directory
    V2_SUBSET_DIR.mkdir(parents=True, exist_ok=True)

    # Copy selected files and collect comments
    all_comments = []
    manifest_bmj = []
    manifest_esr = []

    for src_file, record, count in selected_bmj:
        dest = V2_SUBSET_DIR / src_file.name
        shutil.copy2(src_file, dest)
        for c in record["comments"]:
            c["category"] = None
            all_comments.append(c)
        manifest_bmj.append((src_file.name, count, record.get("manuscript", {}).get("title", "—")))

    for src_file, record, count in selected_esr:
        dest = V2_SUBSET_DIR / src_file.name
        shutil.copy2(src_file, dest)
        for c in record["comments"]:
            c["category"] = None
            all_comments.append(c)
        manifest_esr.append((src_file.name, count, record.get("manuscript", {}).get("title", "—")))

    # Write comments JSON
    comments_file = V2_SUBSET_DIR / "subset-v2-comments.json"
    with open(comments_file, "w", encoding="utf-8") as f:
        json.dump(all_comments, f, indent=2, ensure_ascii=False)

    # Write manifest
    manifest_path = V2_SUBSET_DIR / "subset-v2-manifest.md"
    total_comments = len(all_comments)
    lines = [
        "# V2 Curated Subset Manifest",
        "",
        f"**Created:** 2026-03-10",
        f"**Total files:** {len(selected_bmj) + len(selected_esr)} ({len(selected_bmj)} BMJ + {len(selected_esr)} ESR)",
        f"**Total comments:** {total_comments}",
        "",
        "---",
        "",
        "## BMJ Files",
        "",
        "| File | Comments | Topic |",
        "|------|----------|-------|",
    ]
    bmj_total = 0
    for name, count, title in manifest_bmj:
        lines.append(f"| {name} | {count} | {title[:80]} |")
        bmj_total += count
    lines.append(f"\n**BMJ subtotal:** {bmj_total} comments")

    lines.extend([
        "",
        "## ESR Files",
        "",
        "| File | Comments | Topic |",
        "|------|----------|-------|",
    ])
    esr_total = 0
    for name, count, title in manifest_esr:
        lines.append(f"| {name} | {count} | {title[:80]} |")
        esr_total += count
    lines.append(f"\n**ESR subtotal:** {esr_total} comments")

    with open(manifest_path, "w") as f:
        f.write("\n".join(lines) + "\n")

    print(f"\nOutput:")
    print(f"  Files copied to: {V2_SUBSET_DIR}")
    print(f"  Comments file: {comments_file} ({total_comments} comments)")
    print(f"  Manifest: {manifest_path}")


if __name__ == "__main__":
    run_selection()
