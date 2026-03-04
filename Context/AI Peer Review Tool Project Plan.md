**Project:** AI-powered peer review simulation tool for Edanz website
**Goal:** Convert researchers into Custom Science customers by offering personalized, AI-driven manuscript feedback
**Inspired by:** M3's "Tanimura-san AI" approach (context + LLM + structured output)
**Created:** 2026-03-03

---

## Vision

A website tool where researchers upload their manuscript (or key sections) and receive peer-review-style feedback: what's weak, what needs fixing, and how Edanz experts can help. Enough insight to spark interest; not so much they can DIY it.

**V1 scope:** Generic "top impact factor biomedical journal" review. Not journal-specific.

**UX (TBD):** Chatbot, guided experience, or downloadable report. Decision deferred until James weighs in on output design.

---

## Phase 1: Data Collection & Structuring
**Timeline:** Now through Tuesday March 10
**Goal:** Assemble raw training data in organized folders

### Internal Data (Ron)

| Source                                       | Location             | Filter                                     | Target Volume       | Status                           |
| -------------------------------------------- | -------------------- | ------------------------------------------ | ------------------- | -------------------------------- |
| ESR reports                                  | Azure storage        | Biomedical (field of research), Healthcare | 50                  | Point Claude at folders          |
| Peer review comments (from customer files)   | Customer project DB  | Filename contains "reviewer"               | 50 sets             | Hard to get internally. Use BMJ. |
| Response letters (PBP + review edits)        | Customer project DB  | Biomedical, Healthcare                     |                     | Point Claude at folders          |
| Pharma team expert review + manuscripts      | Pharma project files | Top journals (Lancet, Nature, NEJM, JAMA)  | ~50 (all available) |                                  |
| Video feedback transcripts (Liam's sessions) | Internal             | Biomedical                                 | TBD                 |                                  |
Approach:
- Start with sharepoint as it has easiset access
- File name will contain 'reviewer' and possibly 'do not edit'
**Layered pyramid for peer review data:**
- Tier 1 (most common): Reviewer comments only
- Tier 2: Comments + response letters
- Tier 3 (most valuable, least available): Comments + responses + revised manuscripts

**Key:** Manuscripts alone aren't useful. Manuscripts paired with expert/reviewer comments are gold.

### External Data (Tom + Sam)

| Source                                                     | Owner        | Target Volume      | Status     |
| ---------------------------------------------------------- | ------------ | ------------------ | ---------- |
| BMJ published peer review comments                         | Tom (manual) | 10-50 sets         |            |
| Academic publications on journal acceptance (Nature, etc.) | Sam          | Key studies        | Identified |
| Journal guidance / aims & scope (top biomedical)           | Sam          | Top 10-20 journals |            |
| ChatGPT rejection reasons report                           | Tom          | Already have       | Done       |
| Ad hoc sources (Reddit, blogs)                             | Sam          | Curated selection  | Identified |
| Expert sources (Journalogy, etc.)                          | Sam          | Key articles       | Identified |


---

## Phase 2: Feedback Framework Design
**Timeline:** Week of March 10 (pre-sprint)
**Goal:** Define what our AI reviewer actually evaluates

### M3 Parallel
M3 identified 5 scoring categories from 900 classified comments. We need our equivalent: the recurring patterns in peer review feedback for biomedical manuscripts.

### Tasks
- [ ] Analyze collected peer review comments for recurring themes
- [ ] Identify top 5-8 evaluation categories (e.g., methodology rigor, statistical validity, novelty/contribution, clarity of writing, ethical considerations, reference completeness)
- [ ] Define scoring rubric per category
- [ ] **James review:** Get editorial/scientific input on categories and rubric
- [ ] Define the "balance point": enough feedback to intrigue, not enough to self-serve

### Key Question
What does a researcher need to hear that makes them think "I need expert help" rather than "I can fix this myself"?

---

## Phase 3: V1 Prototype (Gemini Gem)
**Timeline:** Wednesday March 11 sprint (2-4pm) + follow-up
**Goal:** Working prototype with real data

### Sprint Plan (March 11)
1. Load collected data into Gemini Gem
2. Use M3's approach: LLM labels and categorizes the raw data
3. Build initial prompt with scoring framework
4. Test with sample manuscripts
5. Evaluate output quality

### Data Structuring (per M3 method)
1. Extract relevant comments/feedback from raw files
2. Use AI to label each comment by category
3. Use AI to generate the labeling prompt itself (M3's shortcut)
4. Review and refine labels (spot-check, not exhaustive)

### Output Design (TBD with James)
- Score card (like M3's 25-point BQC)
- Narrative summary of key issues
- Specific revision suggestions (calibrated: helpful but not complete)
- Clear CTA toward Edanz Custom Science services

---

## Phase 4: V2 Iteration & Validation
**Timeline:** March 12-20 (estimated)
**Goal:** Refined prototype with validated accuracy

### Tasks
- [ ] Prompt tuning based on V1 output review
- [ ] Accuracy validation: have editors score same manuscripts, compare to AI scores
- [ ] Adjust scoring calibration (M3 found ~3-point variance acceptable)
- [ ] Refine output tone and format based on team feedback
- [ ] Test "conversion balance": does the output drive action?

---

## Phase 5: Production Planning
**Timeline:** TBD based on V2 results
**Goal:** Define path to customer-facing tool

- UX/UI design decisions
- Data privacy and manuscript handling
- Integration with website
- Legal/ethical review (AI + academic manuscripts)
- Customer testing

---

## Team & Roles

| Person | Role | Focus |
|--------|------|-------|
| Sam | Project lead, project plan, external data | Overall coordination |
| Tom | Strategic direction, BMJ data, M3 liaison | Quality standards, editorial judgment |
| Ron | Internal data collection and organization | Data engineering |
| James | Feedback framework, output design | Editorial/scientific expertise |
| Spencer | Project management, documentation | Coordination, Monday.com tracking |

---

## Decisions Made

1. **V1 is biomedical only** — our customers are mostly biomedical
2. **V1 is NOT journal-specific** — too complex; generic "top impact factor" framing
3. **Start broad, narrow later** — collect all biomedical, don't over-filter initially
4. **Volume target for V1: ~50 per source** — not comprehensive, just enough to prototype
5. **Gemini Gem for V1** — following M3's approach
6. **"Context is king"** — the LLM is commodity; our proprietary knowledge is the differentiator
7. **Base model selection deferred** — may consult Claude on optimal base model for biomedical content

## Open Questions

1. What should the output look like? (Needs James input)
2. Which base model is best for biomedical content? (Claude, Gemini, GPT?)
3. What's the right "balance point" for feedback depth?
4. How do we handle manuscript privacy/security?
5. How does this connect to Lex long-term?

---

## Key Reference
- M3 "Tanimura-san AI": 107 meetings → 900 comments → labeled → Gemini → 25-point scoring
- Their timeline: ~4-5 months from idea to production
- Our advantage: we have decades of editorial/review data already
