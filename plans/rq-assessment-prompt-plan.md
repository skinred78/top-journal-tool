# Plan: Research Question Assessment Prompt + Validation

## Goal

Draft a system prompt for the research question assessment tool and validate it against known papers to ensure the scoring framework produces accurate, useful results.

---

## Step 1: Draft the system prompt

Create a system prompt for the research question assessment tool, modeled on the existing manuscript assessment prompt (`plans/gem-system-prompt-GM.md`). It would include:

- Role definition (research question evaluator for Big Five journal suitability)
- The 7-dimension scoring framework with anchors (from `research-question-framework.md`)
- Interaction model (researcher uploads manuscript or describes their research question)
- Output format: dimension scores (0-5), brief justification per dimension, total score (0-35), radar chart data, and an overall verdict
- Scoring guidelines to ensure consistency (e.g., cite specific elements from the manuscript that justify each score)

**Decision point:** Should this be a standalone Gem, or eventually integrated into the existing manuscript assessment Gem as an additional section? For now we build it standalone so we can test independently.

## Step 2: Select test papers

Pick ~6 papers with known outcomes:

- 2-3 papers published in Big Five journals (should score high)
- 2-3 papers from good but specialist journals (should score moderate)
- Ideally covering different study types (RCT, observational, meta-analysis)

**Open question:** Do we have specific papers in mind, or should we select well-known examples? We could also use manuscripts from the existing BMJ data if any have full text available.

## Step 3: Run the assessment

Feed each test paper through the prompt and check:

- Do the Big Five papers score higher than the specialist papers?
- Do the individual dimension scores feel right?
- Are the justifications specific and grounded in the paper?
- Does the total score land in the right interpretation band?

## Step 4: Iterate

Adjust the prompt and anchors based on what we find:

- Tighten any dimensions that score inconsistently
- Refine the output format
- Update anchor examples if any levels are ambiguous

---

## Files involved

| File | Role |
|------|------|
| `plans/research-question-framework.md` | Scoring framework (already drafted) |
| `plans/gem-system-prompt-GM.md` | Existing manuscript assessment prompt (reference for structure) |
| `plans/rq-system-prompt.md` | New — the research question assessment system prompt (Step 1 output) |

## Dependencies

- James's feedback on the scoring framework may prompt anchor revisions before or after this work
- Test paper selection needs to happen before Step 3
