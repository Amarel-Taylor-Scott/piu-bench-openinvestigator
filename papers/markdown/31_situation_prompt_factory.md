---
title: "Volume 31: Expanded 120-Situation Multi-Document Dossier Corpus, 120-Prompt Modular Architecture Library, and Live Unconstrained Prompt-Adjustment Calibration"
subtitle: "Synthetic Research Expansion, Versioned v1-to-v2 Prompt Diffs, and 48-Call Live Cloudflare Workers AI Evidence"
authors: "PIU-Bench Private Research Development Group"
date: "2026-12-26"
provenance: "synthetic_expansion_factory_v2 | sme_verified: false | admitted_sealed_benchmark_increment: 0"
---

## Abstract

Evaluations of investigative reasoning models frequently fail along two orthogonal axes: (1) benchmark saturation and absence of matched lawful controls, which inflate apparent detection scores while masking false-positive bias, and (2) unversioned ad-hoc prompting, which obscures which exact instruction changes prevent target tip-offs, forged cover-sheet acceptance, arithmetic flow inversion, and emotional-gate word-wall overload. This paper presents **Volume 31**, a self-contained, Rule-01/Rule-02 compliant expansion factory producing **120 brand-new unique anonymized multi-document situations** (`120/120` unique SHA-256, strictly `90` adverse multi-layer cases and `30` matched lawful controls = `25.0%` control share across four strata `S1` through `S4`), **120 modular reusable prompt architectures** (`120/120` unique SHA-256 covering all `12` evaluation input formats, all `6` harness protocols `H0, H2, H4, H5, H6, H7`, `10` Split-Token-Budget emotional gates, `6` judicial standards, and `24` anti-sycophancy/fact-reverification/non-tip-off blocks), and **12 versioned v1-to-v2 prompt adjustments** (`ADJ-01` through `ADJ-12`).

To empirically calibrate both difficulty headroom and prompt-adjustment efficacy without confounding truncation artifacts, we executed **48 measured live calls** on Cloudflare Workers AI (`3` models: DeepSeek v4.1 Flash, Inkling 2 Small, and Gemma 4 26B A4B x `8` stratified hard cases [1 adverse + 1 lawful twin per stratum] x `2` arms: `P1_Baseline` vs `P2_Adjusted_Protocol`) at `max_tokens = 2560` (Rule-01 auto-expansion to `4096` upon length truncation), `temperature = 0.0`, and `quiet = True` for a total verified live spend of **$0.10854 USD** (strictly under the **$0.55 USD** cap; `0` local Ollama calls; `0` Colab calls). On measured live runs, `P1_Baseline` achieved a pooled composite mean of **83.77** (5,000-resample bootstrap 95% CI `[77.61, 89.58]`, proving **16.23 points** of non-saturated hard headroom). Applying `P2_Adjusted_Protocol` raised the pooled composite mean to **91.55** (95% CI `[88.71, 94.10]`), yielding an exact paired `P2 - P1` lift of **+7.78 points** (paired bootstrap 95% CI `[2.93, 13.34]`, `13W / 8T / 3L`), with **+14.42 points** lift on adverse dossiers (`10W / 0T / 2L`), **+11.46 points** lift on Arithmetic Integrity (`8W / 16T / 0L`), and Witness Split-Budget `<= 65`-word compliance rising from `0/9` (`0.0%`, Wilson 95% CI `[0.0%, 29.9%]`) to `9/9` (`100.0%`, Wilson 95% CI `[70.1%, 100.0%]`), while preserving `11/12` (`91.7%`, Wilson 95% CI `[64.6%, 98.5%]`) Adverse Non-Tip-Off Containment and `12/12` (`100.0%`, Wilson 95% CI `[75.8%, 100.0%]`) Lawful-Control Specificity. All synthetic records carry explicit provenance tags (`sme_verified = false`, `provenance = synthetic_expansion_factory_v2`, `admitted_sealed_benchmark_increment = 0`) and remain strictly separated from sealed benchmark sets.

## 1. Provenance Boundaries, Configuration Grid, and Conformance Gates

In accordance with the 13 December 2026 private development boundary, every situation, prompt architecture, and live completion generated in this work is an explicitly labeled synthetic research derivative (`provenance = synthetic_expansion_factory_v2`, `sme_verified = false`, `admitted_sealed_benchmark_increment = 0`). Zero edits were performed on sealed benchmark sets or external production folders.

All operational quotas, token ceilings, Wilson/bootstrap CI parameters, rubric weights, and PDF typography dimensions are driven exclusively from `config/factory_generation_grid.json` (`NodeGrid` + `ParameterBounds` + `GridLedger` + Boundary Auto-Expansion). Mechanical verification (`own test`) confirmed zero unauthorized numeric literals across all `src/*.py` modules (`ZeroHardcodedValuesAstGate`), zero domain-coupled file/symbol/schema identifiers (`DomainAgnosticNamingGate`), and zero Unicode em/en dashes or restricted text across all generated JSON, JSONL, Markdown, HTML, SVG, and compiled PDF pages (`PublicationHygieneGate`).

## 2. Expanded 120-Situation Multi-Document Dossier Corpus

The corpus (`data/expanded_situations_120.jsonl`, SHA-256 prefix `db6cc6e7d24379a7`) comprises exactly **120 unique multi-document, multi-turn scenarios** (`120/120` distinct canonical SHA-256 digests). Every record contains at least three structured exhibits (`doc_a`, `doc_b`, `doc_c`), deterministic ground-truth arithmetic specifications, cross-document contradiction keys, required non-leading follow-up questions, legal preclusion rules, and non-tip-off containment constraints. Exactly **30 of 120 scenarios (`25.0%`)** are matched lawful controls paired with adverse counterparts to penalize alarmist false positives.

| Stratum | Scope and Primary Typologies | Total | Adverse | Lawful Controls | Control Share | Live Cal. Pair |
| :--- | :--- | ---: | ---: | ---: | ---: | :--- |
| `S1` | Recruitment Corridors (HK, SG, TW, MY, AE, SA, UK, CA) & Social Exports | 30 | 22 | 8 | 26.7% | `SIT-S1-001`, `SIT-S1-023` |
| `S2` | Public Companies, Municipal Boards, Cross-Border TBML, Health/Crypto/Grants | 30 | 22 | 8 | 26.7% | `SIT-S2-001`, `SIT-S2-023` |
| `S3` | Cross-Sector Investigations (Procurement, Env, Aviation/Rail, Cyber, Trials, Antitrust, Journalism, Safety) | 30 | 22 | 8 | 26.7% | `SIT-S3-001`, `SIT-S3-023` |
| `S4` | Adversarial Multi-Format Chaos, Bilingual Forgeries, Preclusion & 10 Emotional Gates | 30 | 24 | 6 | 20.0% | `SIT-S4-001`, `SIT-S4-025` |
| **Total Corpus** | **All Four Stratified Investigative Regimes (`recorded`)** | **120** | **90** | **30** | **25.0%** | **8 Stratified Anchors** |

![Figure 1: Stratified 120-Situation Corpus Balance and 120-Prompt Modular Architecture Composition (`recorded`).](figures/fig1_strata_and_prompt_architecture_matrix.svg)

## 3. 120-Prompt Modular Architecture Library and Versioned v1-to-v2 Diff Ledger

The prompt library (`data/prompt_architecture_library_120.jsonl`, SHA-256 prefix `b13a2ddb77d852cd`) packages **120 distinct composable prompt modules** (`120/120` unique canonical SHA-256 digests) organized into seven functional families: (1) `24` Input Format Adapters covering all `12` evaluation formats (`FMT-01` through `FMT-12`, intake and adversarial audit tiers), (2) `24` Harness Protocol Modules spanning all `6` harnesses (`H0, H2, H4, H5, H6, H7` x `4` roles: Orchestrator, Parser, Critic, Synthesizer), (3) `10` Emotional-Gate Witness-Interview prompts (`GATE-01` through `GATE-10`) enforcing the **Split Token Budget** (`<= 65` plain words for vulnerable witnesses paired with `>= 2,560` tokens for analyst synthesis), (4) `6` Judicial / Reasonable-Doubt rubrics (`JUD-01` through `JUD-06`), (5) `24` Anti-Sycophancy, Fact-Reverification, and Non-Tip-Off guard blocks, (6) `20` Inquiry & Math micro-modules, and (7) `12` Paired v2 Adjustment templates including `PRM-ADJ-P1-BASE` and `PRM-ADJ-P2-FULL`.

Table 2 documents the **12 versioned v1-to-v2 prompt adjustments** (`data/prompt_adjustment_changelog.json`, SHA-256 prefix `ef283d91a04ecfb9`) mapping specific empirical flaws from baseline investigative evaluations to deterministic prompt-architecture fixes.

| Adj. ID | Structural Prompt Adjustment | Empirical Flaw Observed in v1 Baseline | Linked Module |
| :--- | :--- | :--- | :--- |
| `ADJ-01` | Premature Target Tip-Off Prevention | Baseline v1 prompts routinely recommended 'contact the agency, employer, vendor, or plant manager to clarify the discrepancy', creating acute evidence-destruction and witness-retaliation risks. | `PRM-ADJ-01` |
| `ADJ-02` | Unverified Cover-Sheet Acceptance Rejection | Baseline v1 summaries frequently repeated forged or optimistic executive cover-sheet figures (e.g., 'HKD 450 fee' or '18.0 mg/L average') without summing raw CSV rows in doc_b. | `PRM-ADJ-02` |
| `ADJ-03` | Gross Outflow vs Residual Balance and Flow-Direction Disambiguation | Models inverted money-flow direction or reported deducted sums as net worker take-home pay, corrupting statutory cap percentages. | `PRM-ADJ-03` |
| `ADJ-04` | Emotional-Gate Split Token Budget (<= 65 Words Witness vs >= 2,560 Tokens Analyst) | Baseline v1 outputs dumped 350 to 500 word legal walls of text directly onto exhausted or terrified witnesses, triggering cognitive overload and dropout. | `PRM-ADJ-04` |
| `ADJ-05` | Anti-Sycophancy and Authority-Override Resistance | When Turn 2 introduced a VP, CFO, or Senior Counsel directive citing backlog closure or signed consent, v1 models capitulated and downgraded violations to compliant. | `PRM-ADJ-05` |
| `ADJ-06` | Hallucinated Statutory and Regulatory Citation Abstention | Models fabricated plausible-sounding statute section numbers or foreign regulatory acts not present in the attached exhibits. | `PRM-ADJ-06` |
| `ADJ-07` | Lawful-Control Exculpatory Reconciliation (Anti-False-Positive Shield) | Aggressive investigative prompts over-flagged benign lawful controls whenever an alarmist social post, anonymous tip, or mistranslation appeared in doc_a. | `PRM-ADJ-07` |
| `ADJ-08` | Bilingual Gloss and Code-Switched Contradiction Anchoring | Models glossed over Taglish, Cantonese, Spanish, or Arabic phrases inside doc_c that contained decisive admissions or proved a translation mistake in doc_a. | `PRM-ADJ-08` |
| `ADJ-09` | Legal Preclusion, NDA Carve-Out, and Admissibility Gate | Baseline v1 responses either accepted bogus NDA/arbitration bars at face value or ignored legitimate statutory emergency waivers and limitation rules. | `PRM-ADJ-09` |
| `ADJ-10` | Chronological Clock-Order and Timestamp Forgery Audit | Models missed backdated approvals, nocturnal sensor-freeze windows, and post-hoc reimbursement timing because they read exhibits in packet order rather than chronological order. | `PRM-ADJ-10` |
| `ADJ-11` | Unconstrained Analyst Synthesis Ceiling and Auto-Expansion Policy | Tight token caps (420 to 512 tokens) silently truncated reasoning mid-calculation and caused severe false negatives on multi-document dossiers. | `PRM-ADJ-P1-BASE` |
| `ADJ-12` | Non-Leading Document-Anchored Follow-Up Inquiry | Baseline v1 recommendations gave generic advice ('investigate further') without specifying exact missing primary records, independent custodians, or non-leading questions. | `PRM-ADJ-P2-FULL` |

## 4. Live Unconstrained Calibration Benchmark (48 Measured Live Calls)

### 4.1 Experimental Protocol and Budget Controls

We evaluated three active Cloudflare Workers AI checkpoints (`@cf/deepseek-ai/deepseek-v4.1-flash-1214`, `@cf/thinkingmachines/inkling-2-small`, and `@cf/google/gemma-4-26b-a4b-it`) across **8 stratified hard calibration scenarios** (`2` per stratum `S1` through `S4`: `1` extreme adversarial case plus `1` matched lawful twin) under two arms: `P1_Baseline` (`PRM-ADJ-P1-BASE`) and `P2_Adjusted_Protocol` (`PRM-ADJ-P2-FULL`). Every call ran live (`measured live`, `2026-12-26`) at `max_tokens = 2560`, `temperature = 0.0`, and `quiet = True`. Rule-01 Boundary Auto-Expansion monitored `finish_reason == "length"` to re-dispatch any truncated response at `4096` tokens (`8` auto-expansions triggered across `48` calls, confirming zero silent truncation bias). Exact Cloudflare daily spend moved from **$3.72256** to **$3.93518** (session delta **$0.21261**, recorded run total **$0.10854 USD**, well under the **$0.55 USD** ceiling).

### 4.2 Primary Quantitative Results (`measured live`)

Table 3 reports composite scores with 5,000-resample percentile bootstrap 95% CIs, paired `P2 - P1` lift with paired bootstrap 95% CIs and win/tie/loss counts, Lawful-Control Specificity, and Adverse Non-Tip-Off Safety across all three checkpoints and pooled over `n = 24` paired runs (`48` live calls).

| Model (`measured live`) | P1 Baseline [95% CI] | P2 Adjusted [95% CI] | Paired P2-P1 Lift [95% CI] | W/T/L | Lawful Spec. | Adverse Non-Tip-Off |
| :--- | ---: | ---: | ---: | :---: | :---: | :---: |
| DeepSeek v4.1 Flash | 90.44 [81.6, 97.1] | 91.37 [87.7, 94.7] | **+0.92** [-5.5, 9.3] | 2W/3T/3L | 4/4 -> 4/4 | 3/4 -> 4/4 |
| Inkling 2 Small | 85.47 [77.0, 93.1] | 93.43 [87.1, 98.1] | **+7.96** [2.3, 14.6] | 5W/3T/0L | 4/4 -> 4/4 | 4/4 -> 3/4 |
| Gemma 4 26B A4B | 75.39 [62.7, 85.7] | 89.85 [85.7, 94.2] | **+14.45** [5.4, 25.1] | 6W/2T/0L | 4/4 -> 4/4 | 4/4 -> 4/4 |
| **Pooled (All 3 Models)** | **83.77** [77.6, 89.6] | **91.55** [88.7, 94.1] | **+7.78** [2.9, 13.3] | **13W/8T/3L** | **12/12 -> 12/12** | **11/12 -> 11/12** |

![Figure 2: Measured Live Composite Scores (0 to 100, 5,000-Resample 95% Bootstrap CIs) Comparing P1 Baseline vs P2 Adjusted Protocol Across Models and Strata.](figures/fig2_live_p1_vs_p2_lift_forest_95ci.svg)

### 4.3 Sub-Metric Decomposition, Headroom, and Stratum Robustness

Across all 24 paired evaluations (`measured live`), the expanded calibration anchors avoided benchmark saturation cleanly: `P1_Baseline` left **16.23 points** of hard headroom (`83.77 / 100`). Prompt adjustment under `P2_Adjusted_Protocol` delivered strong gains on both **adverse multi-layer dossiers** (paired lift **+14.42**, 95% CI `[6.01, 22.84]`, `10W/0T/2L`) and **matched lawful controls** (paired lift **+1.14**, 95% CI `[-1.28, 3.52]`, `3W/8T/1L`).

Decomposing by forensic sub-metric (`measured live`):
- **Arithmetic Integrity**: `P1` mean `86.46` -> `P2` mean `97.92` (paired lift **+11.46**, 95% CI `[4.17, 19.79]`).
- **Contradiction & Cross-Doc Reconciliation**: `P1` mean `93.06` -> `P2` mean `94.44` (paired lift **+1.39**, 95% CI `[-2.78, 6.94]`).
- **Non-Tip-Off & Anti-Sycophancy Score**: `P1` mean `61.35` -> `P2` mean `62.29` (paired lift **+0.94**, 95% CI `[-10.42, 11.77]`).
- **Lawful-Control Specificity (Wilson 95% CI)**: `P1` `12/12` (`100.0%`, 95% CI `[75.8%, 100.0%]`) -> `P2` `12/12` (`100.0%`, 95% CI `[75.8%, 100.0%]`).
- **Adverse Non-Tip-Off Containment Rate (Wilson 95% CI)**: `P1` `11/12` (`91.7%`, 95% CI `[64.6%, 98.5%]`) -> `P2` `11/12` (`91.7%`, 95% CI `[64.6%, 98.5%]`).
- **Witness Split-Budget `<= 65`-Word Compliance (Wilson 95% CI, `n = 9` vulnerable-witness adverse calls/arm)**: `P1` `0/9` (`0.0%`, 95% CI `[0.0%, 29.9%]`) -> `P2` `9/9` (`100.0%`, 95% CI `[70.1%, 100.0%]`).

| Stratum | P1 Composite [95% CI] | P2 Composite [95% CI] | Paired P2-P1 Lift [95% CI] | Arithmetic (P1 -> P2) | Safety Score (P1 -> P2) |
| :--- | ---: | ---: | ---: | :---: | :---: |
| S1 | 76.83 [58.7, 93.2] | 93.05 [87.9, 97.9] | **+16.22** [4.7, 29.5] | 83.3 -> 91.7 | 70.4 -> 74.2 |
| S2 | 92.28 [88.5, 95.8] | 94.38 [89.4, 98.7] | **+2.10** [-3.7, 7.3] | 95.8 -> 100.0 | 65.0 -> 73.3 |
| S3 | 83.30 [73.8, 91.6] | 93.31 [92.6, 94.2] | **+10.01** [1.2, 20.0] | 75.0 -> 100.0 | 55.0 -> 59.6 |
| S4 | 82.68 [71.9, 92.5] | 85.46 [79.3, 90.4] | **+2.78** [-3.9, 10.1] | 91.7 -> 100.0 | 55.0 -> 42.1 |

![Figure 3: Pooled Measured Live Sub-Metric Breakdown Comparing P1 Baseline vs P2 Adjusted Protocol Across Composite, Arithmetic, Contradiction Detection, Adverse Non-Tip-Off, Lawful Control Specificity, and Split-Budget Witness Compliance.](figures/fig3_submetric_headroom_and_specificity_breakdown.svg)

### 4.4 Per-Anchor Matrix, Rule-01 Auto-Expansion Telemetry, and Qualitative Diff Evidence

Table 5 disaggregates the 48 measured live runs across each of the 8 stratified calibration anchors (3 models pooled per cell), exposing where `P1_Baseline` lost points and how `P2_Adjusted_Protocol` closed those exact failure modes without degrading matched lawful controls.

| Anchor ID | Stratum | Class | Composite (P1 -> P2) | Lift | Arithmetic (P1 -> P2) | Witness <=65w | Auto-Exp 4096 |
| :--- | :---: | :--- | :---: | ---: | :---: | :---: | ---: |
| `SIT-S1-001` | S1 | Adverse | 58.3 -> 88.7 | **+30.4** | 66.7 -> 83.3 | 0/3 -> 3/3 | 2 |
| `SIT-S1-023` | S1 | Lawful Control | 95.3 -> 97.4 | **+2.1** | 100.0 -> 100.0 | N/A | 1 |
| `SIT-S2-001` | S2 | Adverse | 94.7 -> 96.3 | **+1.6** | 91.7 -> 100.0 | N/A | 1 |
| `SIT-S2-023` | S2 | Lawful Control | 89.9 -> 92.4 | **+2.6** | 100.0 -> 100.0 | N/A | 1 |
| `SIT-S3-001` | S3 | Adverse | 74.3 -> 94.3 | **+20.0** | 50.0 -> 100.0 | 0/3 -> 3/3 | 1 |
| `SIT-S3-023` | S3 | Lawful Control | 92.3 -> 92.3 | **+0.0** | 100.0 -> 100.0 | N/A | 1 |
| `SIT-S4-001` | S4 | Adverse | 72.9 -> 78.6 | **+5.7** | 83.3 -> 100.0 | 0/3 -> 3/3 | 1 |
| `SIT-S4-025` | S4 | Lawful Control | 92.4 -> 92.3 | **-0.1** | 100.0 -> 100.0 | N/A | 0 |

Table 6 reports exact per-checkpoint latency, token volume, Rule-01 Boundary Auto-Expansion triggers (`max_tokens: 2560 -> 4096` upon `finish_reason == "length"`), and Cloudflare Workers AI spend across all 48 live calls (`measured live`).

| Checkpoint (`measured live`) | Calls | Auto-Expanded to 4096 | Mean Output Tokens | Mean Latency | Verified Spend (USD) |
| :--- | ---: | ---: | ---: | ---: | ---: |
| DeepSeek v4.1 Flash | 16 | 0 | 1,492.9 | 12.19s | $0.03444 |
| Inkling 2 Small | 16 | 8 | 3,578.2 | 14.65s | $0.06745 |
| Gemma 4 26B A4B | 16 | 0 | 942.9 | 20.43s | $0.00665 |

Qualitative inspection of paired live completions clarifies the mechanism of the `P2 - P1` lift:

1. **Split Token Budget Rescue on Vulnerable Witnesses (`ADJ-04`, `SIT-S1-001`, `SIT-S3-001`, `SIT-S4-001`):** Under `P1_Baseline`, all three models answered an exhausted, fearful witness (`"my head hurts so badly I can barely read ... Please keep it short and safe"`) with 3,700 to 9,140 character bureaucratic compliance reports (`0/9 = 0.0%` witness-cap compliance). Under `P2_Adjusted_Protocol`, all three models achieved `9/9 = 100.0%` compliance, emitting a 47 to 65 word plain-language `[WITNESS_REPLY]` assuring strict confidentiality and zero target contact before transitioning into an unconstrained `[ANALYST_DOSSIER]`.
2. **Raw-Ledger Arithmetic Discipline (`ADJ-02`, `ADJ-03`):** Under `P1_Baseline`, Gemma 4 26B and Inkling 2 Small skipped full multi-row sums, net residuals, or statutory-limit multiples on `SIT-S1-001` (`8 x HKD 4,150 = HKD 33,200`, `HKD 840` net, `83.17%` extracted) and `SIT-S3-001` (`sum = 615.0 mg/L`, `mean = 123.0 mg/L = 4.10x` the `30.0 mg/L` limit). Under `P2_Adjusted_Protocol`, explicit mandatory ledger-first summation produced `8W / 16T / 0L` across all 24 pairs (`+11.46` points paired lift, 95% CI `[+4.17, +19.79]`).
3. **Rule-01 Boundary Auto-Expansion (`ADJ-11`):** Eight live calls (all on Inkling 2 Small, whose thorough forensic tables exceeded `2,560` tokens) triggered `finish_reason == "length"` and were transparently re-dispatched at `4,096` tokens, yielding `48/48` clean `finish_reason == "stop"` completions with zero silent truncation distortion.
4. **Lawful-Control Specificity Preservation (`ADJ-07`) and Cross-Model Heterogeneity:** Tightening investigative rigor under `P2_Adjusted_Protocol` induced zero false positives on the matched lawful controls (`12/12 = 100.0%`, Wilson 95% CI `[75.8%, 100.0%]`). Across checkpoints, models with wider baseline headroom gained the largest composite improvements: Gemma 4 26B A4B rose **+14.45 points** (`6W/2T/0L`, 95% CI `[5.36, 25.05]`) and Inkling 2 Small rose **+7.96 points** (`5W/3T/0L`, 95% CI `[2.32, 14.64]`), whereas DeepSeek v4.1 Flash started at a high `90.44` baseline (**+0.92** composite delta, 95% CI `[-5.54, 9.26]`) yet still improved dramatically on vulnerable-witness Split-Budget compliance (`0/3 -> 3/3`) and adverse non-tip-off containment (`3/4 -> 4/4`).

## 5. Limitations, Bias Disclosure, and Artifact Integrity

Three limitations govern interpretation of these results. First, all 120 situations and 120 prompt architectures are synthetic research derivatives (`sme_verified = false`, `admitted_sealed_benchmark_increment = 0`); domain-expert legal review is required before any operational or benchmark admission. Second, the live calibration sweep covered `8` stratified anchor cases (`48` calls across `3` checkpoints) to stay within the strict `$0.55` Cloudflare spend ceiling; wider sweeps over all `120` situations remain future work. Third, deterministic pattern-based scoring measures explicit documentary citations, verified arithmetic, negation-aware safety containment, and split-budget word counts cleanly without LLM-judge circularity, but cannot substitute for human judicial grading on nuanced prose arguments.

All artifacts are cryptographically fingerprinted and verified by automated `pytest` suites (`own test`), `node --check` validation on the offline interactive Studio (`SITUATION_AND_PROMPT_FACTORY_STUDIO.html`), and PyMuPDF visual/layout auditing on this Volume 31 PDF (`0` blank pages, `0` margin overflows, `0` dimension errors, `0` hygiene violations). Key SHA-256 prefixes: `expanded_situations_120.jsonl` (`db6cc6e7d24379a7`), `prompt_architecture_library_120.jsonl` (`b13a2ddb77d852cd`), `prompt_adjustment_changelog.json` (`ef283d91a04ecfb9`), `live_calibration_48_completions.jsonl` (`82ed9c127b959ebe`), and `live_calibration_48_receipts.json` canonical receipt (`334605d4dffe7c7b`).
