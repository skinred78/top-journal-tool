# Data Extraction Pipeline — Plan

**Created:** 2026-03-04 (Gemini)
**Updated:** 2026-03-04 (Codex review incorporated)
**Status:** Approved — implementing

---

## Goal

Build a Python extraction pipeline that converts raw BMJ (PDF) and ESR (PDF + DOCX) files into a **unified JSON format** suitable for AI-driven category labeling (M3 approach). This is the foundation step before loading data into the Gemini Gem prototype.

---

## Unified Schema

### Document-Level Record

Each source folder produces one document record:

```json
{
  "id": "bmj-01",
  "source_type": "bmj",
  "manuscript": {
    "title": "Vitamin D Supplementation Prior to IVF...",
    "text": "<full extracted manuscript text>"
  },
  "comments": [
    { ... }
  ],
  "metadata": {
    "decision": "major_revision",
    "journal": "BMJ",
    "field": null
  }
}
```

For ESR:

```json
{
  "id": "esr-01",
  "source_type": "esr",
  "manuscript": {
    "title": "Changes in surgeons' non-technical skills...",
    "text": "<full extracted manuscript text>"
  },
  "comments": [
    { ... }
  ],
  "metadata": {
    "target_journal": "The Journal of Patient Safety",
    "target_audience": "surgeons, OR personnel...",
    "reviewer_name": "Sushil Dawka, MBBS MS",
    "field": null
  }
}
```

### Comment-Level Record

Every individual critique point — whether from a BMJ reviewer, the BMJ committee, or an ESR report — becomes one comment:

```json
{
  "comment_id": "bmj-01-c003",
  "comment_text": "More information on blinding success evaluation is needed.",
  "source_type": "bmj",
  "source_section": "committee",
  "severity": null,
  "category": null
}
```

| Field | BMJ | ESR |
|-------|-----|-----|
| `source_section` | `"committee"` or `"reviewer_1"`, `"reviewer_2"`, etc. | `"major"` or `"minor"` |
| `severity` | `null` (AI assigns later) | `"major"` or `"minor"` (from summary section) |
| `category` | `null` (AI assigns later) | `null` (AI assigns later) |

> **Note:** ESR severity is pre-labeled from the report's summary section. BMJ severity starts null — the AI can infer it, or we can use it as unlabeled data. Both approaches are valid for M3-style labeling.

---

## Extraction Logic

### BMJ Extraction

**Input:** `BMJ data/BMJ{N}/` containing `Original.pdf`, `peer review comments.pdf`, `Final.pdf`

**Step 1: Extract manuscript text**
- Use `pdfminer` to extract text from `Original.pdf`
- Capture title from first lines of text

**Step 2: Parse peer review comments PDF**
The BMJ peer review PDFs have a consistent structure with clear delimiters:

```
[Editorial cover letter - SKIP]
----------------
Report from The BMJ's research committee meeting:
  [Committee members list]
  Decision: [decision text]
  Detailed comments from the meeting:
  [Numbered committee points - EXTRACT]
----------------
Reviewer: 1
Recommendation:
Comments:
  [Reviewer 1 comments - EXTRACT]
  [BMJ boilerplate text - SKIP]
----------------
Reviewer: 2
...
```

**Parsing rules (primary path):**
1. Split on `"----------------"` delimiter to isolate sections
2. Identify the committee section by `"Report from"` marker
3. Identify reviewer sections by `"Reviewer: N"` marker
4. For committee: extract numbered points (pattern: `N) text...`)
5. For reviewers: extract everything between `"Comments:"` and the next BMJ boilerplate block (identifiable by `"transferred to another BMJ journal"` or `"peer review terms and conditions"`)
6. Split reviewer comment blocks into individual comments. These vary — some are numbered, some are paragraph-based. A reasonable heuristic: split on blank lines or numbered patterns (`1.`, `2.`, `-`, `•`)
7. Extract decision from `"Decision: "` line — **allow null if not found** (per Codex review)

**Fallback path** (per Codex review):
- If delimiter-based parsing fails or produces zero comments, fall back to splitting by `"Reviewer: N"` blocks directly
- If committee markers are missing, set committee comments to empty and continue
- Never fail a file due to missing decision or committee section

> [!IMPORTANT]
> BMJ reviewer comments vary in structure quite a bit. Some reviewers use numbered lists, others write flowing paragraphs with embedded suggestions. The extraction should preserve the original text chunks rather than over-parsing. The AI labeling step will handle interpretation.

**Step 3: Extract final manuscript (optional)**
- Extract text from `Final.pdf` for potential before/after analysis
- Store alongside but not required for V1

---

### ESR Extraction

**Input:** `ESR Data/J{YYMM}-{ID}/` containing manuscript `.docx` + review `.pdf`

**Step 1: Extract manuscript text**
- Use `python-docx` to extract text from the `.docx` file
- Capture title from the first non-empty lines

**Step 2: Parse ESR report PDF**
All 11 ESR reports have identical structure (verified). Key extraction targets:

```
Expert Scientific Review Report
[Job code]
Report prepared by: [reviewer name]
Manuscript Summary
Title: [title]
...
[Section-by-section content - OPTIONAL for V1]
...
Summary

Major action points
• [comment 1]
• [comment 2]
...

Minor action points
• [comment 1]
• [comment 2]
...

How can Edanz help?
[CTA text - SKIP]
```

**Parsing rules:**
1. Extract reviewer name from `"Report prepared by: "` line
2. Extract manuscript title from `"Title: "` line after the header
3. Locate `"Summary"` section near end of file
4. Extract all bullet points between `"Major action points"` and `"Minor action points"` → tag `severity: "major"`
5. Extract all bullet points between `"Minor action points"` and `"How can Edanz help?"` → tag `severity: "minor"`
6. **Merge wrapped lines** (per Codex review): parse by bullet starts (`•`, `-`) and append continuation lines until the next bullet or section header. Strip footer noise (`Edanz – Expert Scientific Review Report`, page numbers).
7. Optionally: extract target journal from `"Journal Selection"` section
8. Optionally: extract target audience text

> [!TIP]
> The section-by-section detailed content in the ESR body is also valuable, but for V1 the summary section gives us clean, pre-categorized comments without needing complex parsing of the report body. We can add detailed section extraction later if needed.

---

## Curated Subset Selection

For V1 prototype, **extract all files first**, then select a curated subset from successful extractions:

**Target subset: 5 BMJ + 5 ESR = 10 total**

Selection criteria:
- Pick BMJ sets that have the most reviewers (3-4) for richer comment diversity
- Pick ESR sets with the longest reports (more action points = more data)
- Ensure variety in biomedical fields across the subset
- Only select from files with `status: ok` in the extraction report

---

## Output Structure

```
structured-data/
├── bmj-01.json
├── bmj-02.json
├── ...
├── esr-01.json
├── esr-02.json
├── ...
├── all-comments.json          # Flat list of all comments across all sources
└── extraction-report.md       # Per-file status, parser path, comment counts
```

The `all-comments.json` is the primary input for Phase 2 (AI labeling). It's simply the union of all `comments` arrays from all document records.

---

## Acceptance Criteria (per Codex review)

- `>= 80%` of files produce usable JSON records
- `0` pipeline crashes (failed files are logged and skipped)
- Manual spot-check of 5 files shows comments are mostly intact and not dominated by boilerplate

---

## Implementation Order (per Codex review)

1. Implement ESR extraction first (lower variability, faster win)
2. Implement BMJ primary parser
3. Add BMJ reviewer-block fallback
4. Run all files and generate `extraction-report.md`
5. Select 5 BMJ + 5 ESR from successful extractions

---

## Tech Stack

- **Python 3.9+** (available on system)
- **pdfminer.six** — PDF text extraction (already installed)
- **python-docx** — DOCX text extraction (may need install)
- **json** — output format (stdlib)
- **re** — regex for parsing (stdlib)
- **pathlib** — file handling (stdlib)

---

## Verification Plan

### Automated
1. Run the extraction script on the curated subset
2. Validate output JSON against the schema (all required fields present, no nulls where not expected)
3. Print summary stats: total comments extracted per source, average comment length, any files that failed

### Manual
1. Spot-check 2-3 extracted records against source PDFs to confirm comment text is accurate and complete
2. Verify no boilerplate/noise text leaked into comments
3. Verify ESR severity labels match the source summary sections
