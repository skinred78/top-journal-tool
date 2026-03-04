**For:** Wednesday March 4 follow-up meeting
**Context:** Two sessions on March 3 — M3 AI tool presentation + data exploration

---

## What Are We Building?

An AI tool on the Edanz website that gives researchers **personalized peer-review-style feedback** on their manuscripts. The hook: "See how your paper stacks up against a top impact factor journal." This drives them toward Custom Science services.

**Not** an AI editing tool. A **conversion tool**; enough insight to spark interest, not enough to self-serve.

---

## What We Learned from M3

M3 built a twin "Tanimura-san AI" in ~4 months: scores internal sales proposals against their executive's feedback patterns.

**Their recipe:**
1. Collected 107 meeting transcripts (1-2 months, hardest part)
2. Extracted 900 comments, labeled by category using AI
3. Defined 5 scoring criteria with the executive beforehand
4. Fed everything to Gemini as context
5. Output: 25-point score card + specific revision advice

**Key insights for us:**
- **Context is king** — the LLM is commodity, our proprietary knowledge is the advantage
- Start simple: just upload existing text data and see what comes back
- AI can do the labeling work (they wrote a labeling prompt, AI classified all 900 comments)
- ~3-point score variance between runs is acceptable; 60% precision still beats manual review speed
- Validated accuracy by having humans score the same proposals, then tuned AI to match
- "Don't wait for perfect systems; start with what you have"

---

## Data Sources We Identified

### Internal (Ron)
- **ESR reports**: Azure storage, filter biomedical. Easy access.
- **Peer review comments**: in customer project files (look for "reviewer" in filename). Layered value: comments only → comments + responses → comments + responses + revisions
- **Response letters**: PBP, review edits, peer review response. Contains original comments + actions taken
- **Pharma team expert reviews**: top journal submissions (Lancet, Nature, etc.), ~50 sets. Gold standard.
- **Video feedback transcripts**: Liam's manuscript critique sessions

### External (Tom + Sam)
- **BMJ published peer reviews** — most reliable source, PDFs on each article
- **Academic studies on acceptance** — Nature etc., identified key fatal flaws
- **Journal guidance** — what top journals say they want
- **Unofficial sources** — Reddit, blogs, Journalogy (weight accordingly)
- **ChatGPT rejection reasons report** — already have

---

## Assignments Agreed

| Who | Deliverable                                             | Deadline |
| --- | ------------------------------------------------------- | -------- |
| Ron | Preview of internal data availability (counts, samples) |          |
| Ron | Organized data in folders                               |          |
| Tom | 10-50 BMJ peer review comment sets                      |          |
| Sam | Project plan                                            |          |
| All | **Sprint: build V1 prototype**                          |          |

---

## Key Decisions Already Made

- ✅ V1: biomedical only
- ✅ V1: generic "top impact factor" (not journal-specific)
- ✅ ~50 samples per source for V1
- ✅ Gemini Gem approach for V1 (M3-style)
- ✅ Need to define our "top 5 feedback categories" (M3's equivalent)
- ✅ James to weigh in on output design once project structure is set

## Open for Discussion

- What should the output look like for researchers?
- Which base model? (Biomedical literacy matters)
- How do we handle manuscript privacy?
- When to bring James in (project structure first, then James)
- Monday.com project setup

---

## The M3 Formula (Reference)

```
Proprietary Knowledge (context)
    + Best Available LLM (Gemini/Claude/GPT)
    + Structured Input/Output (prompt engineering)
    = Domain-Specific AI Tool
```

Their key message: "The LLM giants build the engine. Your job is to build the fuel: your unique context, knowledge, and data."
