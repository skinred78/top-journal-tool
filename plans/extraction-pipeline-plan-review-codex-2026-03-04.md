# Extraction Pipeline Plan Review (V1-Calibrated)

**Reviewer:** Codex  
**Date:** March 4, 2026  
**Plan reviewed:** `plans/extraction-pipeline-plan-GM.md`  
**Target quality for V1:** ~80% useful extraction is acceptable

## Executive summary

The plan is good for a V1 prototype and should move forward.  
Only a few changes are needed to avoid avoidable failures in BMJ parsing.  
Everything else can be deferred to V2.

## Must-have adjustments for V1 (do these now)

### 1) BMJ parsing: use fallback logic, not a single strict format

BMJ files in this dataset are close, but not identical. If parsing assumes one exact template, some files will fail or lose comments.

**V1 adjustment**
- Keep current delimiter-based parsing as primary path.
- Add one fallback path: split by `Reviewer: N` blocks when delimiter logic fails.
- If committee markers are missing, continue extraction and set committee comments to empty.

### 2) Decision field: allow missing values

Some BMJ letters do not expose decision text in the same way.

**V1 adjustment**
- Keep `metadata.decision` but allow `null`.
- Never fail the file because decision is missing.

### 3) ESR summary bullets: merge wrapped lines

ESR bullets wrap across lines in extracted PDF text.

**V1 adjustment**
- Parse by bullet starts and append continuation lines until next bullet/header.
- Strip obvious footer noise (`Edanz – Expert Scientific Review Report`, page numbers).

### 4) Add lightweight extraction status logging

For V1, basic transparency is enough.

**V1 adjustment**
- In `extraction-report.md`, include for each file:
  - `status: ok|partial|failed`
  - parser path used (`bmj_primary`, `bmj_reviewer_fallback`, `esr_summary`)
  - comment count extracted

## V1 acceptance criteria (pragmatic)

- `>= 80%` of files produce usable JSON records.
- `0` total pipeline crashes (failed files should be logged and skipped, not terminate run).
- Manual spot-check of 5 files shows comments are mostly intact and not dominated by boilerplate.

## Defer to V2 (not required now)

- Full provenance fields (`source_page_start`, confidence scores)
- Decision normalization enums
- Deterministic subset ranking manifest
- OCR fallback for scanned PDFs
- Strict schema QA thresholds (95%+)

## Suggested implementation order

1. Implement ESR extraction first (faster win, lower variability).
2. Implement BMJ primary parser.
3. Add BMJ reviewer-block fallback.
4. Run all files once and generate `extraction-report.md`.
5. Select 5 BMJ + 5 ESR from extracted outputs for Gem testing.

## Planner handoff note

This V1 should optimize for speed and usable signal, not perfect parsing.  
If the four must-have adjustments above are included, the plan is appropriately scoped for a prototype.
