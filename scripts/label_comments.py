#!/usr/bin/env python3
"""
Category Discovery & Labeling — Phase 2
Assigns one of 7 discovered categories to each of the 242 subset comments.
"""

import json
from pathlib import Path
from collections import Counter

SUBSET_DIR = Path(__file__).resolve().parent.parent / "structured-data" / "subset"

# ---------------------------------------------------------------------------
# Category definitions
# ---------------------------------------------------------------------------
CATEGORIES = {
    "Methodology & Study Design": (
        "Concerns about how the study was designed or conducted: inclusion/exclusion "
        "criteria, blinding, randomization, sample selection, protocol details, "
        "measurement instruments, data collection procedures, cohort definition, "
        "and study design classification."
    ),
    "Statistical Analysis": (
        "Issues with statistical methods, power calculations, hypothesis testing, "
        "missing data handling, sensitivity analyses, normality testing, post-hoc "
        "comparisons, regression modeling, and type I error control."
    ),
    "Results Reporting & Data Presentation": (
        "How findings are displayed and communicated: table and figure formatting, "
        "numerical precision, confidence intervals, p-value reporting, supplementary "
        "materials organization, units, data completeness, and visual clarity."
    ),
    "Interpretation & Scientific Argument": (
        "How findings are interpreted and discussed: strength of claims, causal "
        "language, framing as positive or negative trial, generalizability, clinical "
        "implications, limitations acknowledgment, and alignment of conclusions "
        "with evidence."
    ),
    "Scholarly Context & References": (
        "Adequacy of literature review and background: missing citations, defining "
        "terms and concepts for readers, identifying knowledge gaps, providing "
        "background information, reference appropriateness, and situating work "
        "within the broader field."
    ),
    "Writing Quality & Clarity": (
        "Language-level issues: terminology precision, phrasing, spelling, "
        "abbreviation expansion, formatting consistency, structural organization "
        "of sections, person-first language, title clarity, and hedging."
    ),
    "Compliance & Editorial Standards": (
        "Journal-specific requirements and editorial process: data and code sharing "
        "policies, patient and public involvement sections, reporting guidelines, "
        "dissemination statements, and procedural editorial instructions."
    ),
}

# Short aliases for the mapping below
METH = "Methodology & Study Design"
STAT = "Statistical Analysis"
RESU = "Results Reporting & Data Presentation"
INTE = "Interpretation & Scientific Argument"
SCHO = "Scholarly Context & References"
WRIT = "Writing Quality & Clarity"
COMP = "Compliance & Editorial Standards"

# ---------------------------------------------------------------------------
# Comment-level labeling  (comment_id -> category)
# ---------------------------------------------------------------------------
LABELS = {
    # === BMJ-BMJ1 (Vitamin D / IVF / PCOS) ===
    "bmj-bmj1-c001": COMP,   # procedural instruction
    "bmj-bmj1-c002": METH,   # blinding, centre effects, adherence
    "bmj-bmj1-c003": STAT,   # power, control group live birth rate
    "bmj-bmj1-c004": STAT,   # missing data imputation rationale
    "bmj-bmj1-c005": SCHO,   # inappropriate reference
    "bmj-bmj1-c006": RESU,   # Table 1 missing data
    "bmj-bmj1-c007": RESU,   # CIs for continuous outcomes
    "bmj-bmj1-c008": RESU,   # figure bars not described
    "bmj-bmj1-c009": RESU,   # CIs for adverse events
    "bmj-bmj1-c010": STAT,   # interaction analysis, FP models
    "bmj-bmj1-c011": RESU,   # Table S7 missing data
    "bmj-bmj1-c012": RESU,   # suggest informative plot
    "bmj-bmj1-c013": METH,   # registered primary outcome discrepancy
    "bmj-bmj1-c014": METH,   # ITT analysis exclusions
    "bmj-bmj1-c015": INTE,   # discuss definitiveness of results
    "bmj-bmj1-c016": METH,   # power calculation, multi-site estimates
    "bmj-bmj1-c017": INTE,   # biologic rationale, why stop supplementation
    "bmj-bmj1-c018": COMP,   # data sharing policy
    "bmj-bmj1-c019": METH,   # protocol standardization critique
    "bmj-bmj1-c020": METH,   # non-standard protocol weakness
    "bmj-bmj1-c021": INTE,   # interpretation of findings
    "bmj-bmj1-c022": COMP,   # boilerplate open peer review
    "bmj-bmj1-c023": COMP,   # boilerplate manuscript transfer

    # === BMJ-BMJ4 (OpenSAFELY chronic conditions / COVID) ===
    "bmj-bmj4-c001": COMP,   # procedural instruction
    "bmj-bmj4-c002": INTE,   # propose mechanisms for findings
    "bmj-bmj4-c003": INTE,   # draw out policy lessons
    "bmj-bmj4-c004": SCHO,   # international context
    "bmj-bmj4-c005": COMP,   # data/code sharing
    "bmj-bmj4-c006": COMP,   # follow requirements list
    "bmj-bmj4-c007": INTE,   # general assessment of contribution
    "bmj-bmj4-c008": METH,   # population representativeness
    "bmj-bmj4-c009": METH,   # definition of incident diagnosis
    "bmj-bmj4-c010": INTE,   # recorded vs true incidence distinction
    "bmj-bmj4-c011": STAT,   # ARIMA modeling assumptions
    "bmj-bmj4-c012": INTE,   # attribution of pandemic vs other drivers
    "bmj-bmj4-c013": INTE,   # heterogeneity across conditions
    "bmj-bmj4-c014": INTE,   # stratified analyses, inequities
    "bmj-bmj4-c015": INTE,   # persistent deficits, clinical implications
    "bmj-bmj4-c016": INTE,   # real-time surveillance novelty
    "bmj-bmj4-c017": RESU,   # Figure 1 clarity
    "bmj-bmj4-c018": WRIT,   # terminology "post-pandemic"
    "bmj-bmj4-c019": SCHO,   # condition exclusion rationale
    "bmj-bmj4-c020": WRIT,   # abstract structure
    "bmj-bmj4-c021": WRIT,   # abstract wording precision
    "bmj-bmj4-c022": SCHO,   # introduction knowledge gap
    "bmj-bmj4-c023": METH,   # inclusion criteria specification
    "bmj-bmj4-c024": METH,   # outcome definitions / code sets
    "bmj-bmj4-c025": RESU,   # Table 1 format
    "bmj-bmj4-c026": RESU,   # supplementary table summary
    "bmj-bmj4-c027": STAT,   # depression coding sensitivity analysis
    "bmj-bmj4-c028": WRIT,   # terminology "deprivation" consistency
    "bmj-bmj4-c029": RESU,   # figure colors, grayscale legibility
    "bmj-bmj4-c030": INTE,   # limitations elaboration
    "bmj-bmj4-c031": INTE,   # generalizability within UK
    "bmj-bmj4-c032": WRIT,   # typographical / formatting
    "bmj-bmj4-c033": SCHO,   # references up to date
    "bmj-bmj4-c034": RESU,   # supplementary materials organization

    # === BMJ-BMJ6 (Edaravone / stroke / TASTE-2) ===
    "bmj-bmj6-c001": COMP,   # procedural instruction
    "bmj-bmj6-c002": METH,   # primary outcome rationale (mRS 0-2)
    "bmj-bmj6-c003": INTE,   # MCID vs observed effect, negative trial
    "bmj-bmj6-c004": INTE,   # cautious interpretation
    "bmj-bmj6-c005": RESU,   # CIs around absolute differences
    "bmj-bmj6-c006": METH,   # placebo rationale
    "bmj-bmj6-c007": INTE,   # generalizability (specialized centers)
    "bmj-bmj6-c008": METH,   # standard of care, prohibited drugs
    "bmj-bmj6-c009": STAT,   # baseline mRS adjustment
    "bmj-bmj6-c010": RESU,   # p-values in Table 1 not required
    "bmj-bmj6-c011": WRIT,   # abstract — describe drug for readers
    "bmj-bmj6-c012": COMP,   # data sharing
    "bmj-bmj6-c013": COMP,   # code sharing
    "bmj-bmj6-c014": WRIT,   # abstract presentation (% randomized)
    "bmj-bmj6-c015": INTE,   # general positive assessment
    "bmj-bmj6-c016": RESU,   # report p-value for sensitivity analysis
    "bmj-bmj6-c017": RESU,   # subgroup interaction direction/magnitude
    "bmj-bmj6-c018": RESU,   # Table 1 statistical tests
    "bmj-bmj6-c019": STAT,   # exploratory eTICI analysis suggestion

    # === BMJ-BMJ7 (NHFOV / preterm infants) ===
    "bmj-bmj7-c001": COMP,   # procedural + stats editor header
    "bmj-bmj7-c002": STAT,   # centre-level adjustment
    "bmj-bmj7-c003": RESU,   # baseline characteristics without p-values
    "bmj-bmj7-c004": SCHO,   # meta-analysis context
    "bmj-bmj7-c005": INTE,   # effect size vs target, negative trial
    "bmj-bmj7-c006": METH,   # unblinded trial, subjective outcome
    "bmj-bmj7-c007": METH,   # small subgroup, reliability
    "bmj-bmj7-c008": METH,   # inclusion criteria clarity
    "bmj-bmj7-c009": COMP,   # data sharing
    "bmj-bmj7-c010": COMP,   # code sharing
    "bmj-bmj7-c011": COMP,   # PPI section missing
    "bmj-bmj7-c012": COMP,   # dissemination statement
    "bmj-bmj7-c013": INTE,   # general assessment + clinical value
    "bmj-bmj7-c014": SCHO,   # rationale for NHFOV in RDS
    "bmj-bmj7-c015": INTE,   # risk of delayed surfactant
    "bmj-bmj7-c016": RESU,   # report Paw data
    "bmj-bmj7-c017": INTE,   # counterintuitive failure data
    "bmj-bmj7-c018": METH,   # RDS vs NARDS disease classification
    "bmj-bmj7-c019": METH,   # RDS diagnosis definition
    "bmj-bmj7-c020": METH,   # surfactant retreatment protocol
    "bmj-bmj7-c021": WRIT,   # "trauma" → "skin trauma"
    "bmj-bmj7-c022": INTE,   # safety discussion, Paw trends
    "bmj-bmj7-c023": METH,   # timing of intervention

    # === BMJ-BMJ8 (PSA retesting) ===
    "bmj-bmj8-c001": METH,   # multi-item: primarily study design concerns
    "bmj-bmj8-c002": METH,   # study period discrepancy
    "bmj-bmj8-c003": METH,   # variable vs exclusion criteria mismatch
    "bmj-bmj8-c004": STAT,   # censoring bias
    "bmj-bmj8-c005": RESU,   # p-value presentation format
    "bmj-bmj8-c006": METH,   # reason for testing, GP guidelines
    "bmj-bmj8-c007": INTE,   # general assessment, reporting improvements
    "bmj-bmj8-c008": WRIT,   # state objective/hypothesis explicitly
    "bmj-bmj8-c009": SCHO,   # explain NICE NG12 guidelines
    "bmj-bmj8-c010": SCHO,   # NICE guidelines age thresholds
    "bmj-bmj8-c011": INTE,   # conclusion not linked to objectives
    "bmj-bmj8-c012": INTE,   # implications for practice
    "bmj-bmj8-c013": RESU,   # SES details in abstract
    "bmj-bmj8-c014": SCHO,   # existing guidelines on retesting
    "bmj-bmj8-c015": WRIT,   # univariable → univariate
    "bmj-bmj8-c016": INTE,   # media effect parallel
    "bmj-bmj8-c017": SCHO,   # symptomatic vs asymptomatic framing
    "bmj-bmj8-c018": RESU,   # consolidate tables/figures

    # === ESR — Etoh (WHO Surgical Safety Checklist) ===
    "esr-J2401-188806-Etoh-FS-RF-c001": WRIT,   # rephrase statement
    "esr-J2401-188806-Etoh-FS-RF-c002": SCHO,   # modify factual claim about SSC
    "esr-J2401-188806-Etoh-FS-RF-c003": INTE,   # delete statement questioning outcomes
    "esr-J2401-188806-Etoh-FS-RF-c004": WRIT,   # rewrite unclear sentence
    "esr-J2401-188806-Etoh-FS-RF-c005": METH,   # instrument description (not Likert)
    "esr-J2401-188806-Etoh-FS-RF-c006": METH,   # describe SSC introduction
    "esr-J2401-188806-Etoh-FS-RF-c007": METH,   # describe SSC reception
    "esr-J2401-188806-Etoh-FS-RF-c008": WRIT,   # terminology: evaluator → subject
    "esr-J2401-188806-Etoh-FS-RF-c009": RESU,   # explain number disparity
    "esr-J2401-188806-Etoh-FS-RF-c010": SCHO,   # cite study on SSC + communication
    "esr-J2401-188806-Etoh-FS-RF-c011": SCHO,   # background on SSC adoption
    "esr-J2401-188806-Etoh-FS-RF-c012": INTE,   # discuss effect on results
    "esr-J2401-188806-Etoh-FS-RF-c013": INTE,   # discuss reasons for low involvement
    "esr-J2401-188806-Etoh-FS-RF-c014": SCHO,   # cite relevant study
    "esr-J2401-188806-Etoh-FS-RF-c015": INTE,   # acknowledge data age limitation
    "esr-J2401-188806-Etoh-FS-RF-c016": SCHO,   # delete/fix reference
    "esr-J2401-188806-Etoh-FS-RF-c017": SCHO,   # clarify NOTSS vs NOTECHS
    "esr-J2401-188806-Etoh-FS-RF-c018": WRIT,   # terminology: peri-operatively
    "esr-J2401-188806-Etoh-FS-RF-c019": WRIT,   # unclear term: greeting
    "esr-J2401-188806-Etoh-FS-RF-c020": WRIT,   # give scale formal name
    "esr-J2401-188806-Etoh-FS-RF-c021": WRIT,   # correct statement on time
    "esr-J2401-188806-Etoh-FS-RF-c022": WRIT,   # ensure scale items unambiguous
    "esr-J2401-188806-Etoh-FS-RF-c023": RESU,   # percentage decimal places
    "esr-J2401-188806-Etoh-FS-RF-c024": RESU,   # comparative count before/after
    "esr-J2401-188806-Etoh-FS-RF-c025": RESU,   # table footnotes format
    "esr-J2401-188806-Etoh-FS-RF-c026": RESU,   # add sign to p-value
    "esr-J2401-188806-Etoh-FS-RF-c027": WRIT,   # group behavioral terms
    "esr-J2401-188806-Etoh-FS-RF-c028": WRIT,   # correct terminology
    "esr-J2401-188806-Etoh-FS-RF-c029": WRIT,   # use 'surgeon' consistently
    "esr-J2401-188806-Etoh-FS-RF-c030": WRIT,   # add hedging 'to our knowledge'

    # === ESR — Sakai (Oral care / geriatric dentistry) ===
    "esr-J2401-189014-Sakai-FS-c001": WRIT,   # revise title
    "esr-J2401-189014-Sakai-FS-c002": METH,   # specify sex, gel, study design
    "esr-J2401-189014-Sakai-FS-c003": RESU,   # clarify significance between time points
    "esr-J2401-189014-Sakai-FS-c004": SCHO,   # literature gaps in introduction
    "esr-J2401-189014-Sakai-FS-c005": METH,   # who performed oral care
    "esr-J2401-189014-Sakai-FS-c006": STAT,   # normality testing, two-tailed
    "esr-J2401-189014-Sakai-FS-c007": STAT,   # post hoc comparisons, type I error
    "esr-J2401-189014-Sakai-FS-c008": SCHO,   # add citations
    "esr-J2401-189014-Sakai-FS-c009": WRIT,   # reorganize intro paragraph
    "esr-J2401-189014-Sakai-FS-c010": METH,   # exclusion criterion (diabetes)
    "esr-J2401-189014-Sakai-FS-c011": METH,   # specify instrument (hygrometer)
    "esr-J2401-189014-Sakai-FS-c012": METH,   # specify timing of oral care
    "esr-J2401-189014-Sakai-FS-c013": METH,   # specify causes of dysphagia
    "esr-J2401-189014-Sakai-FS-c014": RESU,   # remove duplicate table
    "esr-J2401-189014-Sakai-FS-c015": STAT,   # check temp/humidity significance
    "esr-J2401-189014-Sakai-FS-c016": RESU,   # add BMI units
    "esr-J2401-189014-Sakai-FS-c017": RESU,   # specify p-value comparisons
    "esr-J2401-189014-Sakai-FS-c018": RESU,   # provide aspiration pneumonia data
    "esr-J2401-189014-Sakai-FS-c019": SCHO,   # support claim with citation

    # === ESR — Iijima (Rituximab / nephrotic syndrome) ===
    "esr-J2402-189253-Iijima-FS-RF-c001": WRIT,   # rephrase title
    "esr-J2402-189253-Iijima-FS-RF-c002": WRIT,   # rephrase aim in abstract
    "esr-J2402-189253-Iijima-FS-RF-c003": SCHO,   # replace irrelevant reference
    "esr-J2402-189253-Iijima-FS-RF-c004": SCHO,   # define terms for readers
    "esr-J2402-189253-Iijima-FS-RF-c005": SCHO,   # background on rituximab
    "esr-J2402-189253-Iijima-FS-RF-c006": WRIT,   # person-first language
    "esr-J2402-189253-Iijima-FS-RF-c007": WRIT,   # structural: move info to intro
    "esr-J2402-189253-Iijima-FS-RF-c008": WRIT,   # clarify off-label use statement
    "esr-J2402-189253-Iijima-FS-RF-c009": WRIT,   # explain limited trials clearly
    "esr-J2402-189253-Iijima-FS-RF-c010": SCHO,   # provide references for trials
    "esr-J2402-189253-Iijima-FS-RF-c011": METH,   # age range, gender distribution
    "esr-J2402-189253-Iijima-FS-RF-c012": WRIT,   # occurrence → incidence
    "esr-J2402-189253-Iijima-FS-RF-c013": METH,   # adolescent/young adult inclusion
    "esr-J2402-189253-Iijima-FS-RF-c014": SCHO,   # explain disease
    "esr-J2402-189253-Iijima-FS-RF-c015": SCHO,   # elaborate drug problems
    "esr-J2402-189253-Iijima-FS-RF-c016": WRIT,   # expand abbreviation CTCAE
    "esr-J2402-189253-Iijima-FS-RF-c017": METH,   # specify ethnicity
    "esr-J2402-189253-Iijima-FS-RF-c018": WRIT,   # correct spellings
    "esr-J2402-189253-Iijima-FS-RF-c019": WRIT,   # correct institution name
    "esr-J2402-189253-Iijima-FS-RF-c020": WRIT,   # correct spelling
    "esr-J2402-189253-Iijima-FS-RF-c021": WRIT,   # correct auto-correct
    "esr-J2402-189253-Iijima-FS-RF-c022": WRIT,   # citation format

    # === ESR — Koike (SWI / sepsis) ===
    "esr-J2404-191192-Koike-CTM-FS-c001": WRIT,   # expand SWI in title
    "esr-J2404-191192-Koike-CTM-FS-c002": WRIT,   # include MRI in title
    "esr-J2404-191192-Koike-CTM-FS-c003": WRIT,   # clarify extracerebral in title
    "esr-J2404-191192-Koike-CTM-FS-c004": SCHO,   # define sepsis properly
    "esr-J2404-191192-Koike-CTM-FS-c005": SCHO,   # define SAE characteristics
    "esr-J2404-191192-Koike-CTM-FS-c006": SCHO,   # describe SWI technique
    "esr-J2404-191192-Koike-CTM-FS-c007": METH,   # specify extracranial in aim
    "esr-J2404-191192-Koike-CTM-FS-c008": METH,   # explain why patients had MRI
    "esr-J2404-191192-Koike-CTM-FS-c009": SCHO,   # list SOFA score parameters
    "esr-J2404-191192-Koike-CTM-FS-c010": METH,   # include MAP/vasopressors
    "esr-J2404-191192-Koike-CTM-FS-c011": METH,   # explain inclusion criterion
    "esr-J2404-191192-Koike-CTM-FS-c012": SCHO,   # cite basis for count
    "esr-J2404-191192-Koike-CTM-FS-c013": METH,   # explain scoring logic
    "esr-J2404-191192-Koike-CTM-FS-c014": SCHO,   # reference for scoring system
    "esr-J2404-191192-Koike-CTM-FS-c015": WRIT,   # Scale vs Score distinction
    "esr-J2404-191192-Koike-CTM-FS-c016": WRIT,   # correct typo MSLSL → MSLSI
    "esr-J2404-191192-Koike-CTM-FS-c017": RESU,   # add vasopressors to Table 1
    "esr-J2404-191192-Koike-CTM-FS-c018": RESU,   # replace BP with MAP in table
    "esr-J2404-191192-Koike-CTM-FS-c019": INTE,   # moderate causal claims
    "esr-J2404-191192-Koike-CTM-FS-c020": INTE,   # discuss study limitations
    "esr-J2404-191192-Koike-CTM-FS-c021": INTE,   # rewrite conclusion
    "esr-J2404-191192-Koike-CTM-FS-c022": METH,   # delete irrelevant detail
    "esr-J2404-191192-Koike-CTM-FS-c023": WRIT,   # capitalize proper name
    "esr-J2404-191192-Koike-CTM-FS-c024": WRIT,   # expand abbreviation GRE
    "esr-J2404-191192-Koike-CTM-FS-c025": WRIT,   # capitalize Glasgow Coma Scale
    "esr-J2404-191192-Koike-CTM-FS-c026": RESU,   # reformat flowchart figure
    "esr-J2404-191192-Koike-CTM-FS-c027": WRIT,   # correct FIO2 expansion

    # === ESR — IZUMI (Micro endoscopic laminotomy) ===
    "esr-J2405-192080-IZUMI-FS-RF-c001": METH,   # abstract: specify design, demographics
    "esr-J2405-192080-IZUMI-FS-RF-c002": SCHO,   # add citations to Introduction
    "esr-J2405-192080-IZUMI-FS-RF-c003": INTE,   # explain hypothesis basis
    "esr-J2405-192080-IZUMI-FS-RF-c004": SCHO,   # prior studies, literature gaps
    "esr-J2405-192080-IZUMI-FS-RF-c005": SCHO,   # literature data on satisfaction
    "esr-J2405-192080-IZUMI-FS-RF-c006": METH,   # specify age, sex, consecutive
    "esr-J2405-192080-IZUMI-FS-RF-c007": METH,   # exclusion criteria for diseases
    "esr-J2405-192080-IZUMI-FS-RF-c008": METH,   # elaborate exclusion criteria
    "esr-J2405-192080-IZUMI-FS-RF-c009": METH,   # describe scoring system domains
    "esr-J2405-192080-IZUMI-FS-RF-c010": METH,   # describe patient satisfaction survey
    "esr-J2405-192080-IZUMI-FS-RF-c011": METH,   # specify scoring direction
    "esr-J2405-192080-IZUMI-FS-RF-c012": STAT,   # normality testing
    "esr-J2405-192080-IZUMI-FS-RF-c013": STAT,   # paired-sample t test
    "esr-J2405-192080-IZUMI-FS-RF-c014": STAT,   # two-tailed p values
    "esr-J2405-192080-IZUMI-FS-RF-c015": SCHO,   # citations in Discussion
    "esr-J2405-192080-IZUMI-FS-RF-c016": WRIT,   # specify kind of utility
    "esr-J2405-192080-IZUMI-FS-RF-c017": WRIT,   # clarify statement intention
    "esr-J2405-192080-IZUMI-FS-RF-c018": WRIT,   # revise abstract terminology
    "esr-J2405-192080-IZUMI-FS-RF-c019": STAT,   # test correlations
    "esr-J2405-192080-IZUMI-FS-RF-c020": SCHO,   # citations for scoring systems
    "esr-J2405-192080-IZUMI-FS-RF-c021": WRIT,   # methods structure
    "esr-J2405-192080-IZUMI-FS-RF-c022": RESU,   # move table data to text
    "esr-J2405-192080-IZUMI-FS-RF-c023": RESU,   # avoid content duplication
    "esr-J2405-192080-IZUMI-FS-RF-c024": RESU,   # add p values
    "esr-J2405-192080-IZUMI-FS-RF-c025": RESU,   # expand Table 5
    "esr-J2405-192080-IZUMI-FS-RF-c026": RESU,   # add p values to text
    "esr-J2405-192080-IZUMI-FS-RF-c027": METH,   # specify questionnaire in methods
}


# ---------------------------------------------------------------------------
# Main
# ---------------------------------------------------------------------------
def main():
    # Load comments
    with open(SUBSET_DIR / "subset-comments.json") as f:
        comments = json.load(f)

    # Sanity check
    assert len(comments) == 242, f"Expected 242 comments, got {len(comments)}"
    unlabeled = [c["comment_id"] for c in comments if c["comment_id"] not in LABELS]
    if unlabeled:
        print(f"ERROR: {len(unlabeled)} comments without labels:")
        for cid in unlabeled:
            print(f"  {cid}")
        return

    # Apply labels
    for c in comments:
        c["category"] = LABELS[c["comment_id"]]

    # Verify no nulls
    null_cats = [c["comment_id"] for c in comments if c["category"] is None]
    assert not null_cats, f"Null categories: {null_cats}"

    # Write labeled-comments.json
    with open(SUBSET_DIR / "labeled-comments.json", "w", encoding="utf-8") as f:
        json.dump(comments, f, indent=2, ensure_ascii=False)
    print(f"Wrote labeled-comments.json ({len(comments)} comments)")

    # --- Statistics ---
    overall = Counter(c["category"] for c in comments)
    by_source = {}
    for c in comments:
        key = (c["source_type"], c["category"])
        by_source[key] = by_source.get(key, 0) + 1

    by_severity = {}
    for c in comments:
        sev = c.get("severity") or "null"
        key = (sev, c["category"])
        by_severity[key] = by_severity.get(key, 0) + 1

    print("\n=== Distribution ===")
    for cat in CATEGORIES:
        bmj = by_source.get(("bmj", cat), 0)
        esr = by_source.get(("esr", cat), 0)
        total = overall[cat]
        pct = total / len(comments) * 100
        print(f"  {cat:45s}  BMJ={bmj:3d}  ESR={esr:3d}  Total={total:3d} ({pct:.0f}%)")

    print(f"\n  TOTAL: {sum(overall.values())}")

    print("\n=== Severity × Category (ESR only, where severity is known) ===")
    for cat in CATEGORIES:
        maj = by_severity.get(("major", cat), 0)
        mino = by_severity.get(("minor", cat), 0)
        if maj + mino > 0:
            print(f"  {cat:45s}  major={maj:3d}  minor={mino:3d}")


if __name__ == "__main__":
    main()
