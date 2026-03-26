# Plan: Scale Extraction + Auto-Label Pipeline for V2 Data

## Context

The Gemini Gem prototype (Phase 3) is working and tested. Tomorrow's sprint brings researchers and experts to validate the output. The Gem uses `labeled-comments.json` as its knowledge source — real reviewer comments tagged with feedback categories help it ground its assessments.

Currently we have 242 labeled comments from 10 files. The user is adding ~100 new BMJ articles and ~100 new ESR reports to the existing data directories. We need to extract and auto-label a curated subset of ~50 (25 BMJ + 25 ESR) to give the Gem more training data before tomorrow.

## Approach

Two scripts + a Claude Code agent for labeling. No external API keys needed.

### Step 1: Run extraction on all new files

**Modify:** `scripts/extract.py`
- Add `argparse` with `--output-dir` flag (default: `structured-data/`)
- Keep current behavior as default — it already processes all folders in `BMJ data/` and `ESR Data/`
- No other changes needed; the existing extraction logic handles both sources well

**Run:** `python3 scripts/extract.py --output-dir structured-data/full-extraction/`

This extracts everything into a separate directory so we don't overwrite the original 21 files. The extraction report tells us which files succeeded and how many comments each produced.

### Step 2: Select best 50 and assemble subset

**Create:** `scripts/select_subset.py`

Logic:
1. Read all JSON records from the full extraction output
2. Filter to `status: ok` only (skip partial/failed)
3. Exclude the 10 files already in `structured-data/subset/` (avoid duplicates)
4. Rank by comment count descending (more comments = richer data)
5. Pick top 25 BMJ + top 25 ESR (or as many as available)
6. Copy selected JSON files to `structured-data/subset-v2/`
7. Assemble `subset-v2-comments.json` (flat array, category = null)
8. Write `subset-v2-manifest.md` with file list, comment counts, topics

### Step 3: Auto-label comments via Claude Code agent

**No script needed.** Spawn one or more Claude Code agents that:
1. Read `structured-data/subset/labeling-prompt.md` for category definitions and decision rules
2. Read `structured-data/subset-v2/subset-v2-comments.json`
3. Label every comment using the same approach used for V1 (read each comment, assign one of the 7 categories)
4. Write `structured-data/subset-v2/labeled-comments-v2.json`

This is the same process that produced the original 242 labels — just done by an agent instead of interactively. No API keys, no new dependencies, no external calls.

If the comment volume is large (~1000+), we can split across multiple parallel agents, each handling a portion of the comments.

### Step 4: Validate and merge

After labeling:
1. **Distribution check** — Print category proportions and compare against V1 baseline (~21% Methodology, ~21% Writing, etc.). Flag if any category deviates by >10 percentage points.
2. **Merge** — Create `structured-data/subset-v2/labeled-comments-combined.json` combining V1's 242 comments + V2's new comments, all labeled.
3. **Spot-check** — Sample a few comments per category to verify quality.
4. This combined file gets uploaded to the Gem as the new knowledge source.

## Files to modify/create

| File | Action |
|------|--------|
| `scripts/extract.py` | Modify — add `--output-dir` argument |
| `scripts/select_subset.py` | Create — subset selection + assembly |
| `structured-data/full-extraction/` | Created by extraction run |
| `structured-data/subset-v2/` | Created by selection step + labeling |

## Key files to reuse

- `structured-data/subset/labeling-prompt.md` — category definitions and decision rules for labeling
- `structured-data/subset/labeled-comments.json` — V1 ground truth (242 comments)
- `structured-data/subset/category-framework.md` — category definitions with examples
- `scripts/extract.py` — existing extraction logic (proven on 21 files)

## Dependencies

None new. Existing: `pdfminer.six`, `python-docx` (already installed).

## Verification

1. Run extraction → check extraction report for success rate (expect ~80%+)
2. Run subset selection → verify ~50 files selected, manifest looks reasonable
3. Agent labels comments → verify 0 null categories, distribution roughly matches V1
4. Spot-check 5-10 labeled comments manually
5. Upload combined file to Gem and test with a sample manuscript

## Sequence when user is ready

1. User adds new files to `BMJ data/` and `ESR Data/`
2. We run extraction (`scripts/extract.py --output-dir structured-data/full-extraction/`)
3. We run subset selection (`scripts/select_subset.py`)
4. We spawn labeling agent(s) on the extracted comments
5. We merge V1 + V2 labeled comments into one file for the Gem
