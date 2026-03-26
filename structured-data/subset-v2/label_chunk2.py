import json

# Load data
data = json.load(open('/Users/sam/top-journal-tool/structured-data/subset-v2/chunk-2.json'))

# Manual category assignments keyed by comment_id
categories = {
    # bmj-bmj-2025-087367 (NHS primary care access qualitative study)
    "bmj-bmj-2025-087367-c007": "Interpretation & Scientific Argument",        # inconsistency between bullet summary and conclusion framing
    "bmj-bmj-2025-087367-c008": "Writing Quality & Clarity",                   # "clear and well written" — positive assessment of writing
    "bmj-bmj-2025-087367-c009": "Methodology & Study Design",                  # unclear original research aim/design intent
    "bmj-bmj-2025-087367-c010": "Methodology & Study Design",                  # how Healthwatch recruited participants
    "bmj-bmj-2025-087367-c011": "Methodology & Study Design",                  # differences in patient selection method between staff groups
    "bmj-bmj-2025-087367-c012": "Methodology & Study Design",                  # clarification of chart-stimulated recall approach
    "bmj-bmj-2025-087367-c013": "Results Reporting & Data Presentation",       # "clear description" — affirming results presentation
    "bmj-bmj-2025-087367-c014": "Interpretation & Scientific Argument",        # commenting on interest/significance of findings
    "bmj-bmj-2025-087367-c015": "Interpretation & Scientific Argument",        # mismatch in prominence between discussion summary and results
    "bmj-bmj-2025-087367-c016": "Interpretation & Scientific Argument",        # comment on limitations — whether perspectives were congruent
    "bmj-bmj-2025-087367-c017": "Scholarly Context & References",              # limited comparison with other research literature
    "bmj-bmj-2025-087367-c018": "Scholarly Context & References",              # asks for references on demand-side research
    "bmj-bmj-2025-087367-c019": "Scholarly Context & References",              # specific references on continuity and demand
    "bmj-bmj-2025-087367-c020": "Interpretation & Scientific Argument",        # conclusions clearly supported by findings
    "bmj-bmj-2025-087367-c021": "Scholarly Context & References",              # list of references to add
    "bmj-bmj-2025-087367-c022": "Compliance & Editorial Standards",            # BMJ open peer review policy notice
    "bmj-bmj-2025-087367-c023": "Compliance & Editorial Standards",            # rejection transfer notice (BMJ boilerplate)

    # bmj-bmj-2025-087438 (Vitamin D supplementation in PCOS/IVF RCT)
    "bmj-bmj-2025-087438-c001": "Compliance & Editorial Standards",            # "revise per reviewer comments" procedural instruction
    "bmj-bmj-2025-087438-c002": "Methodology & Study Design",                  # multi-part: blinding, dropouts, adherence capture, center effects — majority methodology
    "bmj-bmj-2025-087438-c003": "Interpretation & Scientific Argument",        # clinical applicability of findings given high live birth rate in control
    "bmj-bmj-2025-087438-c004": "Statistical Analysis",                        # imputation of missing continuous outcome data not done per SAP
    "bmj-bmj-2025-087438-c005": "Scholarly Context & References",              # inappropriate reference for FP interaction approach
    "bmj-bmj-2025-087438-c006": "Results Reporting & Data Presentation",       # missing data counts in Table 1
    "bmj-bmj-2025-087438-c007": "Results Reporting & Data Presentation",       # add confidence intervals for continuous outcomes
    "bmj-bmj-2025-087438-c008": "Results Reporting & Data Presentation",       # bars in figure 2 not described
    "bmj-bmj-2025-087438-c009": "Results Reporting & Data Presentation",       # Table S6: add CIs for adverse events
    "bmj-bmj-2025-087438-c010": "Statistical Analysis",                        # FP models tested, model fit, CI labelling in figure S1
    "bmj-bmj-2025-087438-c011": "Methodology & Study Design",                  # what data was missing that excluded patients from complete case analysis
    "bmj-bmj-2025-087438-c012": "Results Reporting & Data Presentation",       # suggest new plots of serum levels vs time
    "bmj-bmj-2025-087438-c013": "Compliance & Editorial Standards",            # clinical pregnancy rate registered as primary but reported as secondary
    "bmj-bmj-2025-087438-c014": "Methodology & Study Design",                  # 11 randomised patients excluded from ITT — clarify
    "bmj-bmj-2025-087438-c015": "Interpretation & Scientific Argument",        # how definitive are results given higher-than-expected placebo live birth rate
    "bmj-bmj-2025-087438-c016": "Interpretation & Scientific Argument",        # discussion of power calc estimate and changing patient profile during pandemic
    "bmj-bmj-2025-087438-c017": "Interpretation & Scientific Argument",        # biological rationale: why stop supplementing at trigger day
    "bmj-bmj-2025-087438-c018": "Compliance & Editorial Standards",            # BMJ mandatory data sharing policy
    "bmj-bmj-2025-087438-c019": "Writing Quality & Clarity",                   # extensive line-by-line rewrites throughout manuscript
    "bmj-bmj-2025-087438-c020": "Methodology & Study Design",                  # weakness: non-standard protocol (GnRH agonist vs antagonist, trigger type)
    "bmj-bmj-2025-087438-c021": "Writing Quality & Clarity",                   # continued line edits; rephrase specific sentences
    "bmj-bmj-2025-087438-c022": "Compliance & Editorial Standards",            # BMJ open peer review policy notice
    "bmj-bmj-2025-087438-c023": "Compliance & Editorial Standards",            # rejection transfer notice

    # bmj-bmj-2024-082974 (sex differences in antithrombotic therapy meta-analysis)
    "bmj-bmj-2024-082974-c001": "Methodology & Study Design",                  # request separate comparisons by drug type/DAPT duration
    "bmj-bmj-2024-082974-c002": "Methodology & Study Design",                  # justify exclusion of smaller studies
    "bmj-bmj-2024-082974-c003": "Interpretation & Scientific Argument",        # overall evaluative assessment / general positive framing
    "bmj-bmj-2024-082974-c004": "Methodology & Study Design",                  # combining trials with different hypotheses limits interpretation
    "bmj-bmj-2024-082974-c005": "Interpretation & Scientific Argument",        # "What this study adds" section claims inconsistent with individual trial designs
    "bmj-bmj-2024-082974-c006": "Methodology & Study Design",                  # inclusion of trials with non-current regimens limits applicability
    "bmj-bmj-2024-082974-c007": "Methodology & Study Design",                  # outcome definition: clarify preferred BARC type for major bleeding
    "bmj-bmj-2024-082974-c008": "Methodology & Study Design",                  # ischaemic outcome definitions not specified
    "bmj-bmj-2024-082974-c009": "Results Reporting & Data Presentation",       # heterogeneity (I2) should be reported in text
    "bmj-bmj-2024-082974-c010": "Results Reporting & Data Presentation",       # reporting median PCI/ACS rate and missing CABG/medical therapy proportions
    "bmj-bmj-2024-082974-c011": "Methodology & Study Design",                  # risk of bias assessment — open-label trials may not be low risk
    "bmj-bmj-2024-082974-c012": "Interpretation & Scientific Argument",        # discrepancy with IPD meta-analysis on ticagrelor mortality benefit in women
    "bmj-bmj-2024-082974-c013": "Statistical Analysis",                        # subgroup/sensitivity: trial inclusion in figures 7-9 questioned
    "bmj-bmj-2024-082974-c014": "Results Reporting & Data Presentation",       # ULTIMATE-DAPT/OPT-BIRISK only in bleeding figure — why not others
    "bmj-bmj-2024-082974-c015": "Results Reporting & Data Presentation",       # Table 1: add drug doses, improve treatment strategy descriptions
    "bmj-bmj-2024-082974-c016": "Results Reporting & Data Presentation",       # incorrect description of control arm for two trials
    "bmj-bmj-2024-082974-c017": "Scholarly Context & References",              # provide references for claim about sex-based guideline gaps
    "bmj-bmj-2024-082974-c018": "Scholarly Context & References",              # cite MASTER DAPT analysis on negative selection bias
    "bmj-bmj-2024-082974-c019": "Scholarly Context & References",              # cite recent evidence on sex as predictor of access-site vs spontaneous bleeding
    "bmj-bmj-2024-082974-c020": "Interpretation & Scientific Argument",        # different outcome definitions and adjudication as limitation
    "bmj-bmj-2024-082974-c021": "Results Reporting & Data Presentation",       # inconsistencies in PRISMA flow-chart numbers
    "bmj-bmj-2024-082974-c022": "Compliance & Editorial Standards",            # include PRISMA checklist; consent/COI disclosure boilerplate

    # bmj-bmj-2025-085632 (vernakalant vs procainamide AF cardioversion RCT)
    "bmj-bmj-2025-085632-c001": "Compliance & Editorial Standards",            # "revise per reviewer comments" procedural instruction
    "bmj-bmj-2025-085632-c002": "Interpretation & Scientific Argument",        # high refusal rate implications for generalizability
    "bmj-bmj-2025-085632-c003": "Statistical Analysis",                        # time-to-conversion analysed with linear regression instead of Cox regression per protocol
    "bmj-bmj-2025-085632-c004": "Methodology & Study Design",                  # subgroup analyses deviate from protocol (sex added, HF omitted)
    "bmj-bmj-2025-085632-c005": "Interpretation & Scientific Argument",        # age subgroup disparity not adequately discussed/mentioned in abstract
    "bmj-bmj-2025-085632-c006": "Interpretation & Scientific Argument",        # clinical relevance outside Canada questioned; UK practice prefers electrical cardioversion
    "bmj-bmj-2025-085632-c007": "Statistical Analysis",                        # censoring of non-converters; time-to-event analysis needed
    "bmj-bmj-2025-085632-c008": "Interpretation & Scientific Argument",        # overall evaluative: relevant mainly in Canada; minor points follow
    "bmj-bmj-2025-085632-c009": "Methodology & Study Design",                  # open-label design drawback — reason could be explained
    "bmj-bmj-2025-085632-c010": "Interpretation & Scientific Argument",        # "12-hour window" is arbitrary — not universally applied
    "bmj-bmj-2025-085632-c011": "Interpretation & Scientific Argument",        # progression from pharmaceutical to electrical cardioversion not universal
    "bmj-bmj-2025-085632-c012": "Scholarly Context & References",              # CCS/CAEP recommendations unfamiliar to non-Canadian readers
    "bmj-bmj-2025-085632-c013": "Writing Quality & Clarity",                   # "hypothesize" is wrong — vernakalant faster infusion is known fact
    "bmj-bmj-2025-085632-c014": "Methodology & Study Design",                  # 3-hour AF onset threshold — many now recommend waiting longer
    "bmj-bmj-2025-085632-c015": "Scholarly Context & References",              # CHADS-65 score not well known outside Canada
    "bmj-bmj-2025-085632-c016": "Writing Quality & Clarity",                   # "age < than versus > 70" should be "≤ versus > 70"
    "bmj-bmj-2025-085632-c017": "Scholarly Context & References",              # CAEP checklist unfamiliar to non-Canadian readers
    "bmj-bmj-2025-085632-c018": "Methodology & Study Design",                  # re-AF during 30-min post-cardioversion counted as failure — merits discussion
    "bmj-bmj-2025-085632-c019": "Methodology & Study Design",                  # endpoint "from start of infusion" asymmetric due to differing infusion lengths
    "bmj-bmj-2025-085632-c020": "Methodology & Study Design",                  # patients with non-AF rhythms treated with trial medication — report results
    "bmj-bmj-2025-085632-c021": "Writing Quality & Clarity",                   # discussion repeats introduction; edit accordingly
    "bmj-bmj-2025-085632-c022": "Interpretation & Scientific Argument",        # cost-effectiveness not generalisable; open peer review boilerplate

    # bmj-bmj-2024-083985 (ultra-brief alcohol intervention RCT Japan)
    "bmj-bmj-2024-083985-c001": "Compliance & Editorial Standards",            # procedural: revise per reviewer comments
    "bmj-bmj-2024-083985-c002": "Methodology & Study Design",                  # ~60% intervention delivery based on participant reporting — power implications
    "bmj-bmj-2024-083985-c003": "Statistical Analysis",                        # Bayes factors not relevant given frequentist power calculation
    "bmj-bmj-2024-083985-c004": "Results Reporting & Data Presentation",       # secondary post-hoc outcome highlighted in abstract — suggest removal
    "bmj-bmj-2024-083985-c005": "Methodology & Study Design",                  # clinician eligibility decisions with knowledge of allocation — bias
    "bmj-bmj-2024-083985-c006": "Methodology & Study Design",                  # discrepancy between trial register primary outcome and paper
    "bmj-bmj-2024-083985-c007": "Methodology & Study Design",                  # crude primary outcome measure; justify selection
    "bmj-bmj-2024-083985-c008": "Interpretation & Scientific Argument",        # surrogate vs patient-centred outcome; sustainability
    "bmj-bmj-2024-083985-c009": "Methodology & Study Design",                  # survey timing and recall bias concerns
    "bmj-bmj-2024-083985-c010": "Interpretation & Scientific Argument",        # generalizability: cultural factors; control sites doing no intervention
    "bmj-bmj-2024-083985-c011": "Results Reporting & Data Presentation",       # share translated version of leaflet
    "bmj-bmj-2024-083985-c012": "Interpretation & Scientific Argument",        # over-optimistic interpretation; recommendations don't follow results
    "bmj-bmj-2024-083985-c013": "Interpretation & Scientific Argument",        # rationale questioned: why would ultra-brief intervention work for complex disorder
    "bmj-bmj-2024-083985-c014": "Results Reporting & Data Presentation",       # report N and event size in Table 2
    "bmj-bmj-2024-083985-c015": "Interpretation & Scientific Argument",        # both groups consumed more alcohol by 24 weeks — impact on interpretation
    "bmj-bmj-2024-083985-c016": "Compliance & Editorial Standards",            # PPI section missing/inadequate; rewrite PPI declaration
    "bmj-bmj-2024-083985-c017": "Compliance & Editorial Standards",            # dissemination statement required
    "bmj-bmj-2024-083985-c018": "Writing Quality & Clarity",                   # title misleading — alcohol seems like the intervention
    "bmj-bmj-2024-083985-c019": "Compliance & Editorial Standards",            # multi-point summary; PPI concern and ethical clarification — majority compliance/editorial
    "bmj-bmj-2024-083985-c020": "Compliance & Editorial Standards",            # BMJ open peer review policy notice
    "bmj-bmj-2024-083985-c021": "Compliance & Editorial Standards",            # rejection transfer notice

    # bmj-bmj-2025-084999 (blood donation honor vs gift model China)
    "bmj-bmj-2025-084999-c001": "Compliance & Editorial Standards",            # procedural: "comments from editorial team"
    "bmj-bmj-2025-084999-c002": "Methodology & Study Design",                  # control group comparability — affluent provinces, other policies
    "bmj-bmj-2025-084999-c003": "Methodology & Study Design",                  # intervention duration too short in Jiangsu/Hebei
    "bmj-bmj-2025-084999-c004": "Writing Quality & Clarity",                   # distinction between two models needs to be made more explicit
    "bmj-bmj-2025-084999-c005": "Statistical Analysis",                        # parallel trend assumption for DiD not demonstrated
    "bmj-bmj-2025-084999-c006": "Results Reporting & Data Presentation",       # move appendix sections to main text; use TIDIeR checklist
    "bmj-bmj-2025-084999-c007": "Interpretation & Scientific Argument",        # generalizability limited by cultural differences in "honor"
    "bmj-bmj-2025-084999-c008": "Compliance & Editorial Standards",            # BMJ code sharing policy
    "bmj-bmj-2025-084999-c009": "Compliance & Editorial Standards",            # PPI statement incorrect
    "bmj-bmj-2025-084999-c010": "Writing Quality & Clarity",                   # general comments intro; positive framing of analysis
    "bmj-bmj-2025-084999-c011": "Interpretation & Scientific Argument",        # premature to conclude honor model effective from limited scope
    "bmj-bmj-2025-084999-c012": "Interpretation & Scientific Argument",        # duration of recognition and repeat donation willingness unexplored
    "bmj-bmj-2025-084999-c013": "Methodology & Study Design",                  # no cost-effectiveness analysis; which services provided
    "bmj-bmj-2025-084999-c014": "Methodology & Study Design",                  # government approval workload not addressed
    "bmj-bmj-2025-084999-c015": "Methodology & Study Design",                  # non-transferable honor card; tracking repeat donors
    "bmj-bmj-2025-084999-c016": "Methodology & Study Design",                  # absence of repeat donation frequency data
    "bmj-bmj-2025-084999-c017": "Interpretation & Scientific Argument",        # no guarantee honor model sustains donations long-term; ethics
    "bmj-bmj-2025-084999-c018": "Interpretation & Scientific Argument",        # premature assertion based on 8-year HIV reduction example
    "bmj-bmj-2025-084999-c019": "Interpretation & Scientific Argument",        # feasibility in developing countries; smart card infrastructure issues

    # bmj-bmj-2025-086026 (colorectal cancer network meta-analysis)
    "bmj-bmj-2025-086026-c001": "Compliance & Editorial Standards",            # procedural: revise per reviewer comments
    "bmj-bmj-2025-086026-c002": "Results Reporting & Data Presentation",       # quality assessment tables in supplement should be highlighted in main text
    "bmj-bmj-2025-086026-c003": "Statistical Analysis",                        # transitivity and consistency model details missing (Table S7/S8)
    "bmj-bmj-2025-086026-c004": "Results Reporting & Data Presentation",       # effect sizes should be in abstract
    "bmj-bmj-2025-086026-c005": "Results Reporting & Data Presentation",       # mislabelled subfigures in figures 4 and 5
    "bmj-bmj-2025-086026-c006": "Compliance & Editorial Standards",            # discrepancies between registry and report
    "bmj-bmj-2025-086026-c007": "Results Reporting & Data Presentation",       # quality assessment and certainty of evidence should be in main text
    "bmj-bmj-2025-086026-c008": "Methodology & Study Design",                  # strategy-based node vs specific regimen/agent — clinical informativeness questioned
    "bmj-bmj-2025-086026-c009": "Writing Quality & Clarity",                   # drug combinations with acronyms confusing for general reader; suggest explanatory box
    "bmj-bmj-2025-086026-c010": "Results Reporting & Data Presentation",       # differences between pairwise and network MA; report N of pairwise
    "bmj-bmj-2025-086026-c011": "Statistical Analysis",                        # single-arm studies: clarify if in NMA and justification
    "bmj-bmj-2025-086026-c012": "Statistical Analysis",                        # use CiNEMA for quality reporting
    "bmj-bmj-2025-086026-c013": "Methodology & Study Design",                  # consider ROBINS-I for observational studies instead of ArRoWS
    "bmj-bmj-2025-086026-c014": "Compliance & Editorial Standards",            # BMJ code sharing policy
    "bmj-bmj-2025-086026-c015": "Compliance & Editorial Standards",            # PPI section required
    "bmj-bmj-2025-086026-c016": "Results Reporting & Data Presentation",       # figures are unreadable
    "bmj-bmj-2025-086026-c017": "Compliance & Editorial Standards",            # no patient representatives involved in review process
    "bmj-bmj-2025-086026-c018": "Compliance & Editorial Standards",            # BMJ open peer review policy notice
    "bmj-bmj-2025-086026-c019": "Compliance & Editorial Standards",            # rejection transfer notice

    # bmj-bmj-2025-086850 (edaravone dexborneol in acute ischemic stroke RCT)
    "bmj-bmj-2025-086850-c001": "Compliance & Editorial Standards",            # procedural: revise per reviewer comments
    "bmj-bmj-2025-086850-c002": "Methodology & Study Design",                  # rationale for mRS 0-2 primary outcome; no patient/carer involvement in design
    "bmj-bmj-2025-086850-c003": "Interpretation & Scientific Argument",        # should this be framed as a negative trial
    "bmj-bmj-2025-086850-c004": "Interpretation & Scientific Argument",        # more cautious interpretation warranted given inconclusive secondary analyses
    "bmj-bmj-2025-086850-c005": "Results Reporting & Data Presentation",       # CI around absolute differences needed
    "bmj-bmj-2025-086850-c006": "Methodology & Study Design",                  # explain use of placebo given TASTE trial results
    "bmj-bmj-2025-086850-c007": "Interpretation & Scientific Argument",        # specialized sites (≥50 procedures) — effect on generalizability
    "bmj-bmj-2025-086850-c008": "Methodology & Study Design",                  # prohibited cytoprotective drugs — impact on control arm usual care
    "bmj-bmj-2025-086850-c009": "Statistical Analysis",                        # should baseline mRS be adjusted for in analysis
    "bmj-bmj-2025-086850-c010": "Statistical Analysis",                        # formal statistical test for Table 1 baseline differences NOT required
    "bmj-bmj-2025-086850-c011": "Writing Quality & Clarity",                   # abstract should briefly describe what edaravone dexborneol is
    "bmj-bmj-2025-086850-c012": "Compliance & Editorial Standards",            # data sharing policy: data must be available at publication
    "bmj-bmj-2025-086850-c013": "Compliance & Editorial Standards",            # code sharing policy
    "bmj-bmj-2025-086850-c014": "Results Reporting & Data Presentation",       # presenting % randomized to each group in abstract is odd/unnecessary
    "bmj-bmj-2025-086850-c015": "Interpretation & Scientific Argument",        # overall positive evaluation of study
    "bmj-bmj-2025-086850-c016": "Results Reporting & Data Presentation",       # report p-value for adjusted OR in sensitivity analysis
    "bmj-bmj-2025-086850-c017": "Results Reporting & Data Presentation",       # subgroup interaction: direction and magnitude not clearly stated in Results
    "bmj-bmj-2025-086850-c018": "Results Reporting & Data Presentation",       # Table 1: add p-values for baseline differences
    "bmj-bmj-2025-086850-c019": "Methodology & Study Design",                  # optional eTICI exploratory analysis suggested; open peer review boilerplate

    # bmj-bmj-2025-087326 (HPV vaccination long-term effectiveness Sweden)
    "bmj-bmj-2025-087326-c001": "Methodology & Study Design",                  # multi-point: causal language, cohort comparability, imputation, table mislabelling, dose info
    "bmj-bmj-2025-087326-c002": "Interpretation & Scientific Argument",        # overall positive evaluation; waning efficacy claim
    "bmj-bmj-2025-087326-c003": "Results Reporting & Data Presentation",       # abstract results: expected cases not given; age-adjustment not stated
    "bmj-bmj-2025-087326-c004": "Results Reporting & Data Presentation",       # focus on new data (longer follow-up, more recent cohort)
    "bmj-bmj-2025-087326-c005": "Methodology & Study Design",                  # unclear whether women born outside Sweden included
    "bmj-bmj-2025-087326-c006": "Methodology & Study Design",                  # how can someone be lost to follow-up other than death/emigration
    "bmj-bmj-2025-087326-c007": "Methodology & Study Design",                  # time-varying exposure: how many vaccinated after 23rd birthday
    "bmj-bmj-2025-087326-c008": "Methodology & Study Design",                  # age at first sexual intercourse percentiles in Swedish females
    "bmj-bmj-2025-087326-c009": "Results Reporting & Data Presentation",       # table column percentages — row percentages preferred
    "bmj-bmj-2025-087326-c010": "Results Reporting & Data Presentation",       # supplement: vaccination uptake by demographic factors within birth cohorts
    "bmj-bmj-2025-087326-c011": "Results Reporting & Data Presentation",       # request figure by birth cohorts like Figure 2
    "bmj-bmj-2025-087326-c012": "Statistical Analysis",                        # incidence rates not comparable across cohorts with different age ranges
    "bmj-bmj-2025-087326-c013": "Interpretation & Scientific Argument",        # WHO threshold comparison misleading (all-age threshold)
    "bmj-bmj-2025-087326-c014": "Scholarly Context & References",              # suggest citing 2010 paper predicting delayed HPV vaccination impact
    "bmj-bmj-2025-087326-c015": "Scholarly Context & References",              # Indian trial (ref 26) lacks no-vaccination arm — not best source
    "bmj-bmj-2025-087326-c016": "Writing Quality & Clarity",                   # paragraph on 20-26 catch-up benefit could be deleted
    "bmj-bmj-2025-087326-c017": "Statistical Analysis",                        # primary analysis doesn't account for herd immunity as claimed
    "bmj-bmj-2025-087326-c018": "Statistical Analysis",                        # suggest combining 16-18 year follow-up group with 13-15 group due to small N
    "bmj-bmj-2025-087326-c019": "Statistical Analysis",                        # split catch-up cohort; estimate effect of vaccination under assumptions

    # bmj-bmj-2024-082104 (NIRS + haemodynamic monitoring in off-pump CABG RCT)
    "bmj-bmj-2024-082104-c001": "Compliance & Editorial Standards",            # procedural: revise per reviewer comments
    "bmj-bmj-2024-082104-c002": "Interpretation & Scientific Argument",        # generalizability: single-center in China, labelled "international"
    "bmj-bmj-2024-082104-c003": "Methodology & Study Design",                  # composite primary outcome rationale; many secondary outcomes; power for delirium
    "bmj-bmj-2024-082104-c004": "Statistical Analysis",                        # standardised differences used for baseline balance, then adjustment — not justified
    "bmj-bmj-2024-082104-c005": "Interpretation & Scientific Argument",        # too specialist for general readers; importance questioned
    "bmj-bmj-2024-082104-c006": "Methodology & Study Design",                  # usual care haemodynamic monitoring not described; between-group management differences
    "bmj-bmj-2024-082104-c007": "Interpretation & Scientific Argument",        # no significant difference — unclear how this changes practice
    "bmj-bmj-2024-082104-c008": "Statistical Analysis",                        # observed complication rate 47% vs estimated 30%/24% — power calc implications
    "bmj-bmj-2024-082104-c009": "Compliance & Editorial Standards",            # more secondary outcomes registered than reported
    "bmj-bmj-2024-082104-c010": "Results Reporting & Data Presentation",       # three baseline tables — consolidate, move some to appendix
    "bmj-bmj-2024-082104-c011": "Results Reporting & Data Presentation",       # flowchart blurred
    "bmj-bmj-2024-082104-c012": "Writing Quality & Clarity",                   # "nice paper" — positive general comment
    "bmj-bmj-2024-082104-c013": "Writing Quality & Clarity",                   # paper title / citation identification line
    "bmj-bmj-2024-082104-c014": "Interpretation & Scientific Argument",        # overall evaluation: largest trial, well-balanced discussion
    "bmj-bmj-2024-082104-c015": "Methodology & Study Design",                  # multi-point: multiple NIRS sites, VOT, AF as outcome, different haemodynamic technologies
    "bmj-bmj-2024-082104-c016": "Methodology & Study Design",                  # blinding clarification; off-pump only; BP management; table suggestion
    "bmj-bmj-2024-082104-c017": "Compliance & Editorial Standards",            # BMJ open peer review policy notice
    "bmj-bmj-2024-082104-c018": "Compliance & Editorial Standards",            # rejection transfer notice

    # bmj-bmj-2024-083800 (PSA testing patterns UK primary care)
    "bmj-bmj-2024-083800-c001": "Methodology & Study Design",                  # multi-point: abstract, lay summaries, harms, data timeliness, cohort definition, exclusions, PSA retesting, follow-up, causal language — majority methodology
    "bmj-bmj-2024-083800-c002": "Methodology & Study Design",                  # study period discrepancy vs protocol (2018 vs 2019)
    "bmj-bmj-2024-083800-c003": "Methodology & Study Design",                  # prostate cancer diagnosis listed as baseline characteristic despite being exclusion criterion
    "bmj-bmj-2024-083800-c004": "Statistical Analysis",                        # bias toward more frequent testers in retesting interval analysis
    "bmj-bmj-2024-083800-c005": "Results Reporting & Data Presentation",       # p-values should be by predictor not predictor category
    "bmj-bmj-2024-083800-c006": "Methodology & Study Design",                  # reason for testing and GP practice guidelines not considered
    "bmj-bmj-2024-083800-c007": "Writing Quality & Clarity",                   # positive intro comment; strengthen reporting
    "bmj-bmj-2024-083800-c008": "Writing Quality & Clarity",                   # objective and hypothesis should be explicitly stated
    "bmj-bmj-2024-083800-c009": "Scholarly Context & References",              # NICE NG12 guidelines need explanation for non-UK readers
    "bmj-bmj-2024-083800-c010": "Scholarly Context & References",              # NICE guideline details on age thresholds and intervals for non-UK readers
    "bmj-bmj-2024-083800-c011": "Writing Quality & Clarity",                   # "organised risk-adapted PSA testing strategy" not clearly linked to objectives
    "bmj-bmj-2024-083800-c012": "Interpretation & Scientific Argument",        # implications for clinical practice and shared decision-making not elaborated
    "bmj-bmj-2024-083800-c013": "Results Reporting & Data Presentation",       # abstract: include specifics on SES associations with PSA testing
    "bmj-bmj-2024-083800-c014": "Scholarly Context & References",              # cite EAU/AUA/NCCN guidelines on evidence-based retesting intervals
    "bmj-bmj-2024-083800-c015": "Writing Quality & Clarity",                   # "univariable" should be "univariate"
    "bmj-bmj-2024-083800-c016": "Interpretation & Scientific Argument",        # media personality effect parallels Angelina Jolie effect
    "bmj-bmj-2024-083800-c017": "Interpretation & Scientific Argument",        # framing of symptomatic PSA testing as preferred may need balance for non-UK readers
    "bmj-bmj-2024-083800-c018": "Results Reporting & Data Presentation",       # too many tables/figures; consolidate and move to supplementary

    # bmj-bmj-2025-086941 (citation lag / "recent" reference staleness Christmas issue)
    "bmj-bmj-2025-086941-c001": "Statistical Analysis",                        # statistical editor: omit formal comparisons; use descriptive stats
    "bmj-bmj-2025-086941-c002": "Statistical Analysis",                        # M-W test comparing groups with overall sample is invalid; omit p-values
    "bmj-bmj-2025-086941-c003": "Results Reporting & Data Presentation",       # order table data by median; present 25th/75th percentiles
    "bmj-bmj-2025-086941-c004": "Results Reporting & Data Presentation",       # add extra table on citation lag by publication year/decade
    "bmj-bmj-2025-086941-c005": "Methodology & Study Design",                  # only first instance of "recent" per paper is a limitation
    "bmj-bmj-2025-086941-c006": "Interpretation & Scientific Argument",        # change over time and field-specific variation in "recent" lag — consider in discussion
    "bmj-bmj-2025-086941-c007": "Methodology & Study Design",                  # methodological choices (best-match sorting, round sample size) reduce reproducibility
    "bmj-bmj-2025-086941-c008": "Compliance & Editorial Standards",            # editorial priority decision
    "bmj-bmj-2025-086941-c009": "Writing Quality & Clarity",                   # writing is charming and witty — appropriate for Xmas issue
    "bmj-bmj-2025-086941-c010": "Interpretation & Scientific Argument",        # main idea is sufficiently novel for Xmas issue
    "bmj-bmj-2025-086941-c011": "Writing Quality & Clarity",                   # could be condensed to research letter; stratifications less interesting
    "bmj-bmj-2025-086941-c012": "Statistical Analysis",                        # p-values to thousandths unclear if serious or joke
    "bmj-bmj-2025-086941-c013": "Results Reporting & Data Presentation",       # Figure 1: add mean/median vertical lines
    "bmj-bmj-2025-086941-c014": "Results Reporting & Data Presentation",       # Figure 2: small N problems; interactive map adds nothing without Ns
    "bmj-bmj-2025-086941-c015": "Writing Quality & Clarity",                   # shorten by 50%, drop figure 2, consider as research letter
    "bmj-bmj-2025-086941-c016": "Writing Quality & Clarity",                   # "n.b. and disclaimer" — trivial aside
    "bmj-bmj-2025-086941-c017": "Compliance & Editorial Standards",            # BMJ open peer review policy notice
    "bmj-bmj-2025-086941-c018": "Compliance & Editorial Standards",            # rejection transfer notice

    # bmj-bmj-2024-083272 (suicide prevention RCT Pakistan)
    "bmj-bmj-2024-083272-c001": "Scholarly Context & References",              # positions work relative to gap in LMIC suicide prevention literature
    "bmj-bmj-2024-083272-c002": "Methodology & Study Design",                  # strengths: retention, adverse event tracking, TAU description needed
    "bmj-bmj-2024-083272-c003": "Interpretation & Scientific Argument",        # low repeat self-harm rate; discordance between distress measures and self-harm outcome
    "bmj-bmj-2024-083272-c004": "Methodology & Study Design",                  # exclusion of diagnosed mental illness; household vs participant income; multiple testing; effect sizes
    "bmj-bmj-2024-083272-c005": "Interpretation & Scientific Argument",        # overall: important work needing clarifications for practice/research
    "bmj-bmj-2024-083272-c006": "Compliance & Editorial Standards",            # consent to publication
    "bmj-bmj-2024-083272-c007": "Compliance & Editorial Standards",            # reviewer name disclosure
    "bmj-bmj-2024-083272-c008": "Compliance & Editorial Standards",            # job title disclosure
    "bmj-bmj-2024-083272-c009": "Compliance & Editorial Standards",            # institution disclosure
    "bmj-bmj-2024-083272-c010": "Compliance & Editorial Standards",            # COI: symposium reimbursement — No
    "bmj-bmj-2024-083272-c011": "Compliance & Editorial Standards",            # COI: speaking fee — No
    "bmj-bmj-2024-083272-c012": "Compliance & Editorial Standards",            # COI: organising education — No
    "bmj-bmj-2024-083272-c013": "Compliance & Editorial Standards",            # COI: research funds — No
    "bmj-bmj-2024-083272-c014": "Compliance & Editorial Standards",            # COI: staff funds — No
    "bmj-bmj-2024-083272-c015": "Compliance & Editorial Standards",            # COI: consulting fees — No
    "bmj-bmj-2024-083272-c016": "Compliance & Editorial Standards",            # COI: employment — No
    "bmj-bmj-2024-083272-c017": "Compliance & Editorial Standards",            # COI: stocks/shares — No

    # bmj-bmj-2025-084906 (tropical cyclone mortality multi-country study)
    "bmj-bmj-2025-084906-c001": "Compliance & Editorial Standards",            # procedural: revise per reviewer comments
    "bmj-bmj-2025-084906-c002": "Scholarly Context & References",              # discuss how this adds to prior TC mortality studies from same group
    "bmj-bmj-2025-084906-c003": "Results Reporting & Data Presentation",       # estimates and CIs should be in tables not only figures
    "bmj-bmj-2025-084906-c004": "Methodology & Study Design",                  # justify exclusion of high-risk cyclone countries (e.g., China)
    "bmj-bmj-2025-084906-c005": "Statistical Analysis",                        # causal framework vs predictive modelling inconsistency; explicit DAG needed
    "bmj-bmj-2025-084906-c006": "Compliance & Editorial Standards",            # code sharing policy
    "bmj-bmj-2025-084906-c007": "Compliance & Editorial Standards",            # open science checklist — general intro
    "bmj-bmj-2025-084906-c008": "Compliance & Editorial Standards",            # provide link to protocol
    "bmj-bmj-2025-084906-c009": "Compliance & Editorial Standards",            # provide pre-registration information
    "bmj-bmj-2025-084906-c010": "Compliance & Editorial Standards",            # share materials
    "bmj-bmj-2025-084906-c011": "Compliance & Editorial Standards",            # data access statement
    "bmj-bmj-2025-084906-c012": "Compliance & Editorial Standards",            # share code
    "bmj-bmj-2025-084906-c013": "Compliance & Editorial Standards",            # citations for materials/data/code
    "bmj-bmj-2025-084906-c014": "Compliance & Editorial Standards",            # software and tools described — OK (positive)
    "bmj-bmj-2025-084906-c015": "Compliance & Editorial Standards",            # open access — OK
    "bmj-bmj-2025-084906-c016": "Compliance & Editorial Standards",            # reporting checklist required (EQUATOR)
    "bmj-bmj-2025-084906-c017": "Compliance & Editorial Standards",            # preprint statement; open peer review boilerplate

    # esr-J2104-157388-Mori_Rev_b1-FS-RF (melatonin/anesthesia study)
    "esr-J2104-157388-Mori_Rev_b1-FS-RF-c001": "Compliance & Editorial Standards",   # follow journal abstract instructions
    "esr-J2104-157388-Mori_Rev_b1-FS-RF-c002": "Compliance & Editorial Standards",   # reduce abstract word count to <200
    "esr-J2104-157388-Mori_Rev_b1-FS-RF-c003": "Writing Quality & Clarity",          # change 'shorter extubation' to 'early extubation'; clarify circadian rhythm statement
    "esr-J2104-157388-Mori_Rev_b1-FS-RF-c004": "Writing Quality & Clarity",          # specify "compare" not "evaluate" in abstract
    "esr-J2104-157388-Mori_Rev_b1-FS-RF-c005": "Scholarly Context & References",     # include brief description of melatonin in Introduction
    "esr-J2104-157388-Mori_Rev_b1-FS-RF-c006": "Writing Quality & Clarity",          # rephrase Meagher et al. statement to apply better to study background
    "esr-J2104-157388-Mori_Rev_b1-FS-RF-c007": "Scholarly Context & References",     # rewrite citations from Guo et al. and Scholtens et al. for accuracy
    "esr-J2104-157388-Mori_Rev_b1-FS-RF-c008": "Writing Quality & Clarity",          # change 'shorter extubation' to 'early extubation' in introduction
    "esr-J2104-157388-Mori_Rev_b1-FS-RF-c009": "Methodology & Study Design",         # clarify anesthesiologist allocation to avoid bias
    "esr-J2104-157388-Mori_Rev_b1-FS-RF-c010": "Writing Quality & Clarity",          # clarify distinction between study objectives and study outcomes in Methods
    "esr-J2104-157388-Mori_Rev_b1-FS-RF-c011": "Scholarly Context & References",     # correct citation from Benloucif et al. relating melatonin assay to sampling frequency
    "esr-J2104-157388-Mori_Rev_b1-FS-RF-c012": "Writing Quality & Clarity",          # change 'salivary melatonin secretion' to 'salivary melatonin levels' throughout
    "esr-J2104-157388-Mori_Rev_b1-FS-RF-c013": "Methodology & Study Design",         # explain why salivary assay preferred over plasma levels
    "esr-J2104-157388-Mori_Rev_b1-FS-RF-c014": "Methodology & Study Design",         # include analysis of xerostomia as confounding factor
    "esr-J2104-157388-Mori_Rev_b1-FS-RF-c015": "Writing Quality & Clarity",          # change 'salivary melatonin secretion' to 'levels' in Conclusion
    "esr-J2104-157388-Mori_Rev_b1-FS-RF-c016": "Writing Quality & Clarity",          # change 'postoperative circadian rhythm' to 'postoperative recovery of circadian rhythm'
    "esr-J2104-157388-Mori_Rev_b1-FS-RF-c017": "Compliance & Editorial Standards",   # add DOI to references — AANA journal requirement
    "esr-J2104-157388-Mori_Rev_b1-FS-RF-c018": "Compliance & Editorial Standards",   # author name format for ref 19 — journal requirement
    "esr-J2104-157388-Mori_Rev_b1-FS-RF-c019": "Compliance & Editorial Standards",   # AMA rule limiting named authors to six
    "esr-J2104-157388-Mori_Rev_b1-FS-RF-c020": "Compliance & Editorial Standards",   # duplicate reference number
    "esr-J2104-157388-Mori_Rev_b1-FS-RF-c021": "Compliance & Editorial Standards",   # duplicate references (2&8, 17&36)
    "esr-J2104-157388-Mori_Rev_b1-FS-RF-c022": "Writing Quality & Clarity",          # rearrange phrases in title for clarity
    "esr-J2104-157388-Mori_Rev_b1-FS-RF-c023": "Writing Quality & Clarity",          # generic drug names need not be capitalized
    "esr-J2104-157388-Mori_Rev_b1-FS-RF-c024": "Compliance & Editorial Standards",   # journal uses title case for article titles
    "esr-J2104-157388-Mori_Rev_b1-FS-RF-c025": "Writing Quality & Clarity",          # TKA not defining characteristic — could remove from title
    "esr-J2104-157388-Mori_Rev_b1-FS-RF-c026": "Writing Quality & Clarity",          # standardize 'salivary melatonin' usage throughout
    "esr-J2104-157388-Mori_Rev_b1-FS-RF-c027": "Writing Quality & Clarity",          # expand 'POD' on first mention in abstract
    "esr-J2104-157388-Mori_Rev_b1-FS-RF-c028": "Writing Quality & Clarity",          # use 'sleep-wake cycle' in Introduction
    "esr-J2104-157388-Mori_Rev_b1-FS-RF-c029": "Writing Quality & Clarity",          # consider deleting D group / S group labels in methodology
    "esr-J2104-157388-Mori_Rev_b1-FS-RF-c030": "Methodology & Study Design",         # describe saliva collection method
    "esr-J2104-157388-Mori_Rev_b1-FS-RF-c031": "Methodology & Study Design",         # mention time of day operation was carried out
    "esr-J2104-157388-Mori_Rev_b1-FS-RF-c032": "Methodology & Study Design",         # mention whether patient eyes were covered during anesthesia
    "esr-J2104-157388-Mori_Rev_b1-FS-RF-c033": "Methodology & Study Design",         # describe ambient illumination level, color, schedule in postoperative ward
    "esr-J2104-157388-Mori_Rev_b1-FS-RF-c034": "Writing Quality & Clarity",          # change 'postoperative analgesia' to 'postoperative pain'
    "esr-J2104-157388-Mori_Rev_b1-FS-RF-c035": "Writing Quality & Clarity",          # correct spelling of fentanyl
    "esr-J2104-157388-Mori_Rev_b1-FS-RF-c036": "Writing Quality & Clarity",          # expand PRE and NMDA on first use
    "esr-J2104-157388-Mori_Rev_b1-FS-RF-c037": "Writing Quality & Clarity",          # timepoints as 7:00 hours format
    "esr-J2104-157388-Mori_Rev_b1-FS-RF-c038": "Writing Quality & Clarity",          # replace 'sleep(ing) time' with 'sleep duration'
    "esr-J2104-157388-Mori_Rev_b1-FS-RF-c039": "Writing Quality & Clarity",          # break fatigue and sleep duration into separate paragraphs
    "esr-J2104-157388-Mori_Rev_b1-FS-RF-c040": "Writing Quality & Clarity",          # all abbreviations in figures expanded in footnotes
    "esr-J2104-157388-Mori_Rev_b1-FS-RF-c041": "Writing Quality & Clarity",          # spelling corrections in tables; footnote for St. Mary's questionnaire
    "esr-J2104-157388-Mori_Rev_b1-FS-RF-c042": "Writing Quality & Clarity",          # replace 'salivary melatonin concentration' with 'salivary melatonin levels'

    # esr-J2310-186212-Mori-FS (case report: delayed bowel perforation)
    "esr-J2310-186212-Mori-FS-c001": "Writing Quality & Clarity",             # consider whether title should say 'delayed perforation' vs 'delayed presentation'
    "esr-J2310-186212-Mori-FS-c002": "Writing Quality & Clarity",             # rephrase introductory sentence in abstract for clarity
    "esr-J2310-186212-Mori-FS-c003": "Writing Quality & Clarity",             # mention patient was being treated for patellar fracture when abdominal symptoms appeared
    "esr-J2310-186212-Mori-FS-c004": "Results Reporting & Data Presentation", # mention delay between trauma and abdominal signs in days
    "esr-J2310-186212-Mori-FS-c005": "Interpretation & Scientific Argument",  # include clear statement of lessons learned from this case
    "esr-J2310-186212-Mori-FS-c006": "Writing Quality & Clarity",             # rewrite opening sentences using different phrases for abstract vs main text
    "esr-J2310-186212-Mori-FS-c007": "Scholarly Context & References",        # consider changing reference for delayed presentation statement
}

# Apply categories
for item in data:
    cid = item['comment_id']
    if cid in categories:
        item['category'] = categories[cid]
    else:
        print(f"MISSING: {cid}")

# Check all assigned
missing = [d['comment_id'] for d in data if d['category'] is None]
print(f"Total: {len(data)}, Missing: {len(missing)}")
if missing:
    for m in missing:
        print(f"  {m}")

# Write output
with open('/Users/sam/top-journal-tool/structured-data/subset-v2/labeled-chunk-2.json', 'w') as f:
    json.dump(data, f, indent=2, ensure_ascii=False)

print("Done.")
PYEOF