# Subset Selection & Phase 2 Prompts

**Created:** 2026-03-04 (Gemini)
**For:** Claude execution

---

## 1. Subset Selection — Recommendation

### Method: Top-N by comment richness + topic diversity

We want the subset that gives the AI labeling step the **most diverse signal** — both in volume and topic variety. The ranking below is based on:
- **Comment count** (more = richer feedback patterns)
- **Topic diversity** (different biomedical fields = broader category discovery)
- **Status = ok** (exclude the 2 partial ESR files with 0 comments)

### Recommended 5+5 Subset

**ESR (5):**

| Rank | File | Comments | Topic |
|------|------|----------|-------|
| 1 | `esr-J2401-188806-Etoh-FS-RF` | 30 | Surgical safety / non-technical skills |
| 2 | `esr-J2404-191192-Koike-CTM-FS` | 27 | Neuroimaging / sepsis |
| 3 | `esr-J2405-192080-IZUMI-FS-RF` | 27 | Postoperative outcomes / patient satisfaction |
| 4 | `esr-J2402-189253-Iijima-FS-RF` | 22 | Pediatric nephrology / rituximab |
| 5 | `esr-J2401-189014-Sakai-FS` | 19 | Geriatric oral health |

**BMJ (5):**

| Rank | File | Comments | Notable |
|------|------|----------|---------|
| 1 | `bmj-bmj4` | 34 | Highest comment count |
| 2 | `bmj-bmj1` | 23 | Rich committee report (18 committee points) |
| 3 | `bmj-bmj7` | 23 | Balanced committee/reviewer split |
| 4 | `bmj-bmj6` | 19 | Longest manuscript (328K chars) |
| 5 | `bmj-bmj8` | 18 | Good mid-range density |

**Subset totals:** 10 records, ~242 comments (of 328 total = 74% of all data)

This gives strong coverage while keeping the dataset manageable for the Gem prototype.

---

## 2. Claude Prompt — Subset Assembly

Copy this prompt to Claude to assemble the curated subset:

---

### PROMPT START

```
# Task: Assemble Curated Subset for V1 Prototype

## Context
We have extracted structured JSON records from 21 source files (BMJ peer reviews + ESR expert reviews) into `structured-data/`. Each file contains a document record with manuscript text, review comments, and metadata.

We need to create a curated 5+5 subset for our Gemini Gem prototype.

## Selected Files

**ESR (5):**
- structured-data/esr-J2401-188806-Etoh-FS-RF.json
- structured-data/esr-J2404-191192-Koike-CTM-FS.json
- structured-data/esr-J2405-192080-IZUMI-FS-RF.json
- structured-data/esr-J2402-189253-Iijima-FS-RF.json
- structured-data/esr-J2401-189014-Sakai-FS.json

**BMJ (5):**
- structured-data/bmj-bmj4.json
- structured-data/bmj-bmj1.json
- structured-data/bmj-bmj7.json
- structured-data/bmj-bmj6.json
- structured-data/bmj-bmj8.json

## Deliverables

1. Create `structured-data/subset/` directory
2. Copy the 10 selected JSON files into `structured-data/subset/`
3. Create `structured-data/subset/subset-comments.json` — a flat array of ALL comments from the 10 selected files only (same shape as `all-comments.json` but filtered to the subset)
4. Create `structured-data/subset/subset-manifest.md` with:
   - List of included files
   - Per-file comment counts
   - Total comment count
   - Brief topic/field description for each file (read the manuscript title to determine this)

## Notes
- Do not modify the source JSON files
- The subset-comments.json is the primary input for Phase 2 (AI category discovery)
- Keep the same JSON structure — just filter to the selected records
```

### PROMPT END

---

## 3. Claude Prompt — Phase 2: AI-Driven Category Discovery

This is the M3-approach prompt. It should be run AFTER the subset is assembled.

---

### PROMPT START

```
# Task: AI-Driven Category Discovery (M3 Approach)

## Context

We are building an AI peer review tool that gives researchers feedback on their biomedical manuscripts. Following the M3 "Tanimura-san AI" approach, we need the AI to discover the recurring categories of feedback from real peer review data — rather than defining categories manually.

We have 242 review comments extracted from two sources:
- **BMJ**: Real peer review comments from BMJ editors and reviewers (external peer review)
- **ESR**: Expert Scientific Review reports from Edanz editors (internal pre-submission review)

The comments are in `structured-data/subset/subset-comments.json`.

## Your Task

### Step 1: Read and understand the comments

Read `structured-data/subset/subset-comments.json`. Each comment has:
- `comment_id`: unique ID
- `comment_text`: the actual critique/feedback text
- `source_type`: "bmj" or "esr"
- `source_section`: where in the review it came from
- `severity`: "major", "minor", or null
- `category`: null (this is what you will fill in)

Understand the range of feedback types across both sources.

### Step 2: Discover categories

Analyze ALL comments and identify the **natural recurring categories** of feedback. Do NOT use a predefined taxonomy. Let the patterns emerge from the data.

Guidelines:
- Aim for **5-8 top-level categories** (M3 used 5 scoring criteria)
- Categories should be distinct but collectively cover ~90%+ of comments
- Categories should be meaningful to a researcher (they'll see these as feedback dimensions)
- Each category should have a clear, concise name and a 1-2 sentence definition
- If a comment spans multiple categories, pick the primary one

### Step 3: Label every comment

Assign each comment to exactly ONE category. Output a labeled version of the comments.

### Step 4: Write the category framework

Create `structured-data/subset/category-framework.md` with:

1. **Category definitions** — name, definition, and 2-3 example comments for each
2. **Distribution table** — how many comments fall into each category, broken down by source (BMJ vs ESR)
3. **Observations** — any patterns you notice:
   - Do BMJ and ESR reviewers emphasize different things?
   - Are certain categories dominated by "major" vs "minor" severity?
   - Are there any categories that only appear in one source?

### Step 5: Output labeled comments

Create `structured-data/subset/labeled-comments.json` — same structure as `subset-comments.json` but with the `category` field filled in for every comment.

Also create `structured-data/subset/labeling-prompt.md` — the prompt/instructions that could be used to label NEW comments against these same categories. This is the reusable labeling prompt for production use (M3's key shortcut: once you have categories, you write a labeling prompt that can classify any future comment).

## Quality Expectations

- Every comment must be labeled (no nulls in category)
- Categories should feel intuitive to a biomedical researcher
- The labeling prompt should be specific enough that another AI instance could use it to label new comments consistently
- The category framework should be clear enough to show to the team (James, Tom) for review

## Output Summary

When done, provide:
1. Number of categories discovered
2. Category names with comment counts
3. Top-level observations about BMJ vs ESR patterns
4. Any comments that were hard to categorize (edge cases)
```

### PROMPT END

---

## Suggested Execution Order

1. Run the **Subset Assembly** prompt first → produces `structured-data/subset/`
2. Run the **Category Discovery** prompt second → produces the labeled data + framework
3. **Gemini reviews** the category framework before proceeding to the Gem prototype build
