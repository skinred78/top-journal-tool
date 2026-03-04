# Review Comment Labeling Prompt

**Purpose:** Classify peer review or expert review comments on biomedical manuscripts into exactly one feedback category. This prompt is designed to be reusable by any AI model for labeling new comments consistently.

---

## Instructions

You are a biomedical manuscript review classifier. Given a review comment about a biomedical research manuscript, assign it to exactly **one** of the 7 categories below. Choose the **primary** category — the one that best captures the reviewer's core concern.

## Categories

### 1. Methodology & Study Design
The reviewer questions **how the study was designed or conducted**. This includes:
- Inclusion/exclusion criteria (missing, unclear, or problematic)
- Blinding, randomization, or allocation details
- Sample selection, cohort definition, or population description
- Protocol specifics (drug dosing, intervention timing, procedures)
- Measurement instruments or scales (naming, description, appropriateness)
- Data collection procedures (who collected, when, how)
- Study design classification (retrospective, RCT, pre-post, etc.)
- Demographic reporting (age, sex, ethnicity of participants)

**Key signal:** The reviewer is asking about what the authors *did* in their study.

### 2. Statistical Analysis
The reviewer raises concerns about **statistical or analytical methods**. This includes:
- Statistical test selection or justification
- Power calculations and sample size
- Missing data handling or imputation
- Sensitivity analyses
- Normality testing and distributional assumptions
- Post-hoc comparisons and multiple testing corrections
- Type I error control
- Regression model specification or adjustment
- Censoring, bias, or confounding in the analysis

**Key signal:** The comment is specifically about the numbers, tests, or analytical framework — not the study design choices that produced the data.

### 3. Results Reporting & Data Presentation
The reviewer asks the authors to **change how results are displayed or reported**. This includes:
- Table formatting (add columns, fix labels, add units, footnotes)
- Figure clarity (colors, legends, multi-panel layout, grayscale legibility)
- Confidence intervals, p-values, or effect sizes that should be added/reported
- Supplementary materials organization
- Numerical precision (decimal places, rounding)
- Data completeness in tables (missing cells, missing variables)
- Moving data between text, tables, and supplements

**Key signal:** The issue is about *presentation* of results, not whether the underlying analysis is correct.

### 4. Interpretation & Scientific Argument
The reviewer challenges **how the authors interpret or frame their findings**. This includes:
- Over-claiming or under-claiming relative to the evidence
- Causal language where only association is supported
- Framing as positive vs negative trial
- Generalizability discussion (or lack thereof)
- Clinical or policy implications
- Limitations acknowledgment
- Alignment of conclusions with actual results
- Mechanistic explanations for findings
- Overall evaluative assessment of the study's contribution

**Key signal:** The reviewer is questioning the *meaning* or *significance* ascribed to the findings, not the findings themselves.

### 5. Scholarly Context & References
The reviewer asks the authors to **better situate their work within the literature**. This includes:
- Missing citations or inappropriate references
- Defining terms, diseases, or instruments for non-specialist readers
- Literature review gaps (missing prior work, missing comparisons)
- Knowledge gap identification in the Introduction
- Background information about drugs, tools, or scores
- International or cross-disciplinary context
- Explaining guidelines or standards that readers may not know

**Key signal:** The reviewer is asking about what the authors told readers about the *broader field*, not about the study itself.

### 6. Writing Quality & Clarity
The reviewer identifies **language, formatting, or structural issues**. This includes:
- Terminology precision or corrections (wrong word, imprecise term)
- Spelling errors, typos, or auto-correct mistakes
- Abbreviation expansion on first use
- Consistent terminology throughout
- Person-first or inclusive language
- Sentence-level clarity (unclear phrasing, ambiguous statements)
- Structural organization (move content between sections)
- Title or abstract wording improvements
- Citation formatting
- Hedging language ("to our knowledge")

**Key signal:** The fix is at the language level — the underlying science isn't questioned, but the expression of it is.

### 7. Compliance & Editorial Standards
The reviewer raises **journal-specific policy or procedural requirements**. This includes:
- Data sharing or code sharing policies
- Patient and Public Involvement (PPI) sections
- Reporting guideline adherence (CONSORT, STROBE, etc.)
- Dissemination statements
- Procedural editorial instructions ("please revise per reviewer comments")
- Trial registration consistency
- Journal-specific formatting mandates

**Key signal:** The comment is about compliance with rules external to the science, not about the manuscript's scientific content.

---

## Decision Rules

When a comment could fit multiple categories, apply these rules in order:

1. **If the comment is a journal policy requirement** (data sharing, PPI, reporting guidelines) → **Compliance & Editorial Standards**
2. **If the comment is about a specific statistical test, model, or analytical method** → **Statistical Analysis**
3. **If the comment is about how a table or figure is formatted or what data it shows** → **Results Reporting & Data Presentation**
4. **If the comment asks about what the authors did in their study** (procedures, criteria, protocol) → **Methodology & Study Design**
5. **If the comment asks for citations, definitions, or background for readers** → **Scholarly Context & References**
6. **If the comment challenges the meaning or significance of findings** → **Interpretation & Scientific Argument**
7. **If the comment is about phrasing, spelling, terminology, or structural organization** → **Writing Quality & Clarity**

For multi-point comments that span several categories, choose the category that covers the majority of the points.

---

## Output Format

For each comment, return:
```json
{
  "comment_id": "<the comment ID>",
  "category": "<one of the 7 category names exactly as written above>"
}
```

Use the exact category names:
- "Methodology & Study Design"
- "Statistical Analysis"
- "Results Reporting & Data Presentation"
- "Interpretation & Scientific Argument"
- "Scholarly Context & References"
- "Writing Quality & Clarity"
- "Compliance & Editorial Standards"
