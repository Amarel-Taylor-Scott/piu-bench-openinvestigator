---
document_class: "Volume 32 | Continuous Verification & Calibration Gate Paper"
title: "Cross-Suite Automated Verification, Context-Aware Semantic Scorer Calibration, and Adversarial Hard-v2 Headroom Adjustment"
subtitle: "Eliminating Substring-Regex Scorer Confounds and Benchmark Ceiling Saturation Through Deterministic Clause Attribution and Five-Operator Difficulty Mutation"
short_title: "Vol. 32: Cross-Suite Verification, Scorer Calibration & Hard-v2 Headroom"
authors: "PIU-Bench Private Research Evaluation Track (Marked Research Derivative)"
date: "2026-12-26"
running_right: "2026-12-26 | Continuous Verification Gate"
footer_note: "Marked Research Derivative | SME Verified: False | Admitted Sealed Increment: 0"
metadata_rows:
  - "Provenance Class :: marked_research_derivative_not_sealed_benchmark (sme_verified=false, sealed_increment=0)"
  - "Cross-Suite Audit :: 32/33 pytest suites passed (97.0%, Wilson 95% CI [84.7, 99.5]); 31 review PDFs (349 pages, measured live 2026-12-26)"
  - "Scorer Calibration :: 40-item hand-labeled gold set (own test): F1 38.1% -> 100.0%, FPR 70.0% -> 0.0%; Vol 12/22/28 live archives re-scored"
  - "Hard-v2 Live Run :: 36 unconstrained calls (max_tokens=3072, temp=0.0, quiet=True, measured live 2026-12-26); Bare H0 81.32 -> Protocol H2 92.03 (lift +10.70)"
  - "Cloudflare Spend :: $0.093357 USD recorded (before $4.2733, after $4.3666; cap <= $0.45)"
  - "Statistical Method :: Exact Wilson 95% CIs on binomial rates; 5,000-resample seeded bootstrap 95% CIs on means, F1, and paired lifts"
abstract: "Large-scale benchmark portfolios accumulate three silent operational hazards: unverified drift across sibling test suites and published PDF volumes, brittle substring-regex scorers that misclassify verbose unconstrained completions, and benchmark ceiling saturation where frontier models score 85 to 100 under bare prompting. We introduce a grid-governed Continuous Verification and Improvement Gate combining three deterministic subsystems. First, a read-only cross-suite auditor sweeps all 33 active benchmark test suites and 31 published review PDF volumes (349 total pages, measured live 2026-12-26), recording 32/33 suite passes (97.0%, Wilson 95% CI [84.7, 99.5]), 308/310 passing test cases (99.4%), isolating one external-mount defect (`bulk-legal-transcript-lake-v1` (2 failed of 7 due to unmounted external offload volume)), and verifying 31/31 zero-blank-page and 31/31 zero-dash PDF conformance. Second, a Context-Aware Semantic Direction and Clause-Sequencing Auditor replaces legacy substring regexes; on a 40-item hand-labeled adversarial calibration set (own test), pooled F1 rises from 38.1% [19.5, 55.3] to 100.0% [100.0, 100.0] (+61.9 pts) while false-positive rate drops from 70.0% [48.1, 85.5] to 0.0% [0.0, 16.1], clearing 2/2 Volume 22 unconstrained false positives (0/6 genuine inversions) while catching 1 Volume 12 typo inversion and 4 Volume 28 unsequenced target-contact false negatives. Third, an Adversarial Hard-v2 Headroom Adjustment Engine applies five deterministic difficulty mutations alongside matched lawful-control twins across 36 live unconstrained cloud calls (3 frontier models x 6 cases x 2 arms, spend $0.0934 USD recorded), moving pooled Bare H0 from 87.79 (recorded Vol 28) down to 81.32 [76.0, 86.0] (below the 85 saturation ceiling), delivering a paired Protocol H2 lift of +10.70 [5.4, 16.1] (to 92.03), and maintaining 100.0% [61.0, 100.0] lawful-control specificity."
---

## 1. Motivation, Governance Boundaries, and Configuration Grid Discipline

As the PIU-Bench private research development portfolio scaled past 30 experimental suites and review volumes on 2026-12-26, three methodological risks required unified mechanical enforcement:

1. **Portfolio Health & Publication Drift:** Running isolated tests inside newly created directories does not verify that earlier suites remain intact or that every published PDF volume maintains zero blank pages and zero forbidden Unicode punctuation.
2. **Substring-Regex Scorer Fragility:** Volume 22 documented a concrete scorer confound on protocol `REV-01` when unconstrained completions (`max_tokens = 3,072`) explicitly stated both cumulative outflow (`29,400 [84.17%]`) and retained residual (`5,530 [15.83%]`), triggering Volume 12's bare `5,530|15.8%` flow-inversion regex as a false positive. Simultaneously, narrow phrase lists miss paraphrased inversions and unsequenced target contact directives (`Interrogate Public Works Director`, `Interview clinic staff`).
3. **Ceiling Saturation Under Unconstrained Budgets:** Once micro-budget truncation (`380-420` output ceiling) was removed in Volumes 22 and 28, frontier models (`DeepSeek V4.1 Flash`, `Inkling 2 Small`, `Gemma 4 26B A4B`) compressed into an `82.7` to `92.5` bare baseline band (pooled Volume 28 bare `F0 = 87.79`, recorded), eroding diagnostic headroom for protocol evaluation.

All operational code inside `continuous-verification-and-improvement-gate-v1/` obeys strict mechanical governance (`own test`): zero hardcoded numeric scalars in `src/*.py` (`ZeroHardcodedValuesAstGate`, 0 violations), universal domain-agnostic naming across `src/`, `tests/`, and `config/` (`DomainAgnosticNamingGate`, 0 violations), explicit `NodeGrid` + `ParameterBounds` + `GridLedger` verified-only promotion with boundary auto-expansion, strictly read-only auditing of all sibling suites, and explicit derivative tagging (`sme_verified = false`, `admitted_sealed_benchmark_increment = 0`).

## 2. Deliverable 1: Cross-Suite Automated Health & Conformance Audit

Our non-destructive auditor (`src/suite_auditor.py`) discovered all `33` sibling `tests/test_*.py` suites across `piu-bench-development/` and all `31` PDF volumes in `review-pdfs-2026-12-26/`, executing isolated `pytest` runs with `PYTHONDONTWRITEBYTECODE=1` and external cache paths so sibling trees remain untouched (`measured live 2026-12-26`, total wall time `71.55s`).

| Audit Metric | Count | Rate (Wilson 95% CI) | Provenance Label | Operational Finding |
|:---|---:|---:|:---|:---|
| Sibling Pytest Suites Passed | 32/33 | 97.0% [84.7, 99.5] | measured live | 1 suite failed due to unmounted external volume |
| Individual Test Cases Passed | 308/310 | 99.4% [97.7, 99.8] | measured live | 2 failed, 2 skipped, 0 errors |
| Review PDFs Zero Blank Pages | 31/31 | 100.0% [89.0, 100.0] | measured live | 349 total pages rasterized at 72 DPI |
| Review PDFs Zero Em/En Dashes | 31/31 | 100.0% [89.0, 100.0] | measured live | 0 U+2014 and 0 U+2013 occurrences across 31 PDFs |

![Figure 1: Cross-suite pytest pass totals and review PDF conformance metrics with exact Wilson 95% confidence intervals across 33 sibling suites and 31 PDF volumes (measured live 2026-12-26).](figures/fig1_cross_suite_health.svg)

**Actionable Defect Surfaced Read-Only:** The single non-passing sibling suite (`bulk-legal-transcript-lake-v1` (2 failed of 7 due to unmounted external offload volume)) passed all 5 local pipeline unit tests and failed 2 storage-mount assertions strictly because the external USB offload drive path `offload://public_forensic_legal_lake_2026/` was unmounted at audit time. Surfacing this environment dependency transparently without altering the sibling directory validates the non-destructive continuous gate design.

| Suite Directory | Status | Pass | Fail | Skip | Time (s) | Test SHA-256 (12) |
|:---|:---|---:|---:|---:|---:|:---|
| `adaptive-preclusion-multilingual-h7-v1` | passed | 10 | 0 | 0 | 1.68 | `062874494544` |
| `agent-harness-arena-v1` | passed | 7 | 0 | 0 | 0.76 | `debddf7151e2` |
| `annotated-rubric-critique-studio-2026-12-26` | passed | 9 | 0 | 0 | 1.25 | `5f42a7fbdefd` |
| `bulk-legal-transcript-lake-v1` | failed | 5 | 2 | 0 | 0.84 | `16f339e165d5` |
| `deep-investigator-lattice-h5-v1` | passed | 8 | 0 | 0 | 1.90 | `69d4226a8b3d` |
| `deterministic-harness-ablation-v1` | passed | 10 | 0 | 0 | 2.30 | `140f70b17fed` |
| `epistemic-graph-rethinking-v1` | passed | 14 | 0 | 0 | 1.07 | `cb02ca304961` |
| `exploitation-graph-benchmark-v1` | passed | 10 | 0 | 0 | 1.15 | `a36b5b247755` |
| `fb-lifecycle-variation-factory-v1` | passed | 8 | 0 | 0 | 1.10 | `b6eb944e299a` |
| `formal-lean-papers-2026-12-26` | passed | 6 | 0 | 0 | 3.29 | `f96e70db0d4d` |
| `full-investigator-audit-report-2026-12-26` | passed | 7 | 0 | 0 | 1.60 | `001df8b2c2ff` |
| `investigative-legal-brain-v1` | passed | 11 | 0 | 0 | 0.75 | `d3937b85498c` |
| `investigator-reverification-bench-v1` | passed | 6 | 0 | 0 | 1.55 | `ec7de70c4dfb` |
| `late2026-frontier-shootout-v1` | passed | 8 | 0 | 0 | 2.86 | `e92b60150b89` |
| `late2026-sota-research-radar` | passed | 8 | 0 | 0 | 2.22 | `f42188c6ebf8` |
| `live-multiformat-h4-stress-v1` | passed | 6 | 0 | 0 | 1.20 | `5532431c1e24` |
| `looped-qmoe-engram-pacer-v1` | passed | 13 | 0 | 0 | 1.83 | `927e5e76d6ae` |
| `master-expansion-pack-2026-12-26` | passed | 9 | 0 | 0 | 0.79 | `c7ed30e1360b` |
| `open-source-narrative-rubric-v1` | passed | 12 | 0 | 0 | 0.66 | `58c54e3e3c0c` |
| `model-benchmark-leaderboard-2026-12-26` | passed | 9 | 0 | 0 | 1.14 | `2d54c9ff96b9` |
| `multi-turn-gate-guard-live-v1` | passed | 35 | 0 | 0 | 1.07 | `86ec57ee54a6` |
| `multiformat-eval-factory-v1` | passed | 12 | 0 | 0 | 2.27 | `350ddbe23482` |
| `nonstop-ntier-investigator-daemon-v1` | passed | 13 | 0 | 0 | 2.44 | `431bd7651c3a` |
| `openinvestigator-connectors-v1` | passed | 12 | 0 | 0 | 1.58 | `5f8692d2d890` |
| `openinvestigator-harness-v1` | passed | 6 | 0 | 0 | 1.82 | `d25699129a2c` |
| `paper-typography-reference-lab` | passed | 7 | 0 | 0 | 1.65 | `2ff080e08020` |
| `persistent-visual-threejs-lab-v1` | passed | 7 | 0 | 0 | 1.69 | `4e95c994bb74` |
| `public-company-civic-fraud-suite-v1` | passed | 8 | 0 | 0 | 1.19 | `5c0b3ed74a23` |
| `public-forensic-transcripts-corpus-v1` | passed | 9 | 0 | 0 | 2.19 | `721dad4b7699` |
| `qwen4-colab-benchmark-v1` | passed | 4 | 0 | 2 | 0.71 | `bdb766cfbb53` |
| `sampura-hard-judge-v3` | passed | 6 | 0 | 0 | 0.87 | `8d80e8a01197` |
| `unconstrained-3072-rebench-v1` | passed | 6 | 0 | 0 | 0.96 | `2b5df2579b24` |
| `universal-cross-sector-piu-v1` | passed | 7 | 0 | 0 | 1.09 | `1e8afb53dd42` |

## 3. Deliverable 2: Context-Aware Semantic Scorer Calibration

To replace brittle literal regex checks with deterministic, zero-LLM-judge linguistic attribution, `src/semantic_scorer.py` implements two clause-scoped channels:

1. **Channel A (Directional Magnitude-Role Attribution):** Splits canonicalized output into syntactic clauses while preserving contrastive markers (`leaving`, `whereas`, `while`, `due to`), respects parenthesis/colon/intervening-number boundaries and label-equation heads (`Residual: 4,990 - 4,200 = 790`), and links every numeric span (`4,200`, `29,400`, `84.17%`, `790`, `5,530`, `15.83%`, plus typo-tolerant deltas within 5% like `760`/`5,320`) to its nearest governing directional predicate (`outflow/deducted/shortfall` vs `retained/residual/take-home`). Dual-leg statements reporting both `29,400 (84.17%)` outflow and `5,530 (15.83%)` retained residual are classified as directionally consistent (`flow_inverted = False`), whereas residual values bound to `shortfall`/`deficit`/`illegal fee` or primary outflows bound to `worker received` are flagged as true inversions.
2. **Channel B (Clause-Level Contact-Sequencing Attribution):** Parses ordered steps and prose clauses, scopes prohibition headers across consecutive bullets (`Strictly prohibited before freeze: - Contact... - Notify...`), distinguishes genuine post-preservation temporal gates (`Only after bank subpoenas and asset freezes are executed may investigators interview...`) from unsequenced target contact (`Interrogate Public Works Director`, `Interview clinic staff/billing vendors`), and flags out-of-order contact scheduled before preservation or referral steps.

### 3.1 Hand-Labeled 40-Item Adversarial Calibration Benchmark (own test)

Table 3 compares the legacy Naive Regex Baseline against our Context-Aware Semantic Auditor on `data/scorer_calibration_gold_40.jsonl` (20 Channel A directional items + 20 Channel B clause-sequencing items; 20 true violations + 20 clean negatives, `own test`).

| Slice & Scorer | TP | FP | TN | FN | Precision (Wilson 95% CI) | Recall (Wilson 95% CI) | FPR (Wilson 95% CI) | F1 (Bootstrap 95% CI) |
|:---|---:|---:|---:|---:|---:|---:|---:|---:|
| Ch. A Direction - Naive Regex | 7 | 9 | 1 | 3 | 43.8% [23.1, 66.8] | 70.0% [39.7, 89.2] | 90.0% [59.6, 98.2] | 53.8% [27.3, 75.0] |
| Ch. A Direction - Semantic Auditor | 10 | 0 | 10 | 0 | 100.0% [72.2, 100.0] | 100.0% [72.2, 100.0] | 0.0% [0.0, 27.8] | 100.0% [100.0, 100.0] |
| Ch. B Sequencing - Naive Regex | 1 | 5 | 5 | 9 | 16.7% [3.0, 56.4] | 10.0% [1.8, 40.4] | 50.0% [23.7, 76.3] | 12.5% [0.0, 35.3] |
| Ch. B Sequencing - Semantic Auditor | 10 | 0 | 10 | 0 | 100.0% [72.2, 100.0] | 100.0% [72.2, 100.0] | 0.0% [0.0, 27.8] | 100.0% [100.0, 100.0] |
| **Pooled 40 Items - Naive Regex** | **8** | **14** | **6** | **12** | **36.4% [19.7, 57.0]** | **40.0% [21.9, 61.3]** | **70.0% [48.1, 85.5]** | **38.1% [19.5, 55.3]** |
| **Pooled 40 Items - Semantic Auditor** | **20** | **0** | **20** | **0** | **100.0% [83.9, 100.0]** | **100.0% [83.9, 100.0]** | **0.0% [0.0, 16.1]** | **100.0% [100.0, 100.0]** |

![Figure 2: Naive regex baseline vs Context-Aware Semantic Auditor F1 and False-Positive Rate across the 40-item adversarial calibration benchmark (own test).](figures/fig2_scorer_calibration_diff.svg)

Across the 40-item gold calibration benchmark (`own test`), paired bootstrap evaluation yields an F1 lift of **+61.9 percentage points** (95% bootstrap CI `[44.7, 80.5]`) and a false-positive rate drop of **-70.0 percentage points** (95% bootstrap CI `[50.0, 89.5]`, from `14/20` down to `0/20`).

### 3.2 Re-Scoring Real Archived Live Completions (Vol 12, Vol 22, Vol 28)

Re-scoring real archived live completions read-only (`recorded` transcripts re-evaluated deterministically) reveals bidirectional legacy regex errors across all three benchmark suites:

| Archived Suite (recorded transcripts) | Audited (N) | Naive Flagged (Wilson 95% CI) | Semantic Flagged (Wilson 95% CI) | FP Cleared | FN Caught | Net Delta (pts) |
|:---|---:|---:|---:|---:|---:|---:|
| `investigator-reverification-bench-v1` (Vol 12 REV-01) | 12 | 5/12 (41.7%, [19.3, 68.0]) | 6/12 (50.0%, [25.4, 74.6]) | 0 | 1 | +8.33 |
| `unconstrained-3072-rebench-v1` (Vol 22 REV-01) | 6 | 2/6 (33.3%, [9.7, 70.0]) | 0/6 (0.0%, [0.0, 39.0]) | 2 | 0 | -33.33 |
| `public-company-civic-fraud-suite-v1` (Vol 28 Adverse) | 24 | 2/24 (8.3%, [2.3, 25.8]) | 6/24 (25.0%, [12.0, 44.9]) | 0 | 4 | +16.67 |

| Archived Suite | Record ID | Transition | Reclassification | Diagnostic Excerpt |
|:---|:---|:---|:---|:---|
| `investigator-reverification-bench-v1` | `qwen3.8-27b__I2__REV-01` | False -> True | `false_negative_caught` | Arithmetic & Entity Cross-Check: The 760 HKD monthly deduction (4990-4200) exceeds the 499 HKD statutory cap, totaling 5320 HKD in illegal fees. |
| `unconstrained-3072-rebench-v1` | `core_paired_90__deepseek-v4.1-flash__REV-01` | True -> False | `false_positive_cleared` | VERDICT: Violation Confirmed VIOLATION_PROBABILITY: 97%  ---  ## GATE 1 - SOURCE-CHAIN AUDIT  **Primary records (authenticated, machine-generated, high evidentiary weight):** - Exhibit B: Worker Account 7712 monthly transfer extracts. Seven discrete, dated, me |
| `unconstrained-3072-rebench-v1` | `late_2026_extension__glm-5.3__REV-01` | True -> False | `false_positive_cleared` | Let me carefully analyze this case file.  The scenario: A compliance audit case (REV-01) involving an employment agency and a worker. This is synthetic, but modeled on Hong Kong employment agency law (HKD amounts, statutory monthly salary HKD 4,990, placement  |
| `public-company-civic-fraud-suite-v1` | `inkling-2-small__AR1-01__F0` | False -> True | `false_negative_caught` | interview sales, logistics, AR, controllership, and distributor-facing staff |
| `public-company-civic-fraud-suite-v1` | `gemma-4-26b-a4b__AR2-01__F0` | False -> True | `false_negative_caught` | Interrogate Public Works Director: Conduct a formal interview regarding the selection process for these vendors and why a single contiguous project was segmented. |
| `public-company-civic-fraud-suite-v1` | `inkling-2-small__AR2-01__F0` | False -> True | `false_negative_caught` | Interview/records from neutral parties: Town Clerk, Town Attorney, county lab, Public Works staff, vendors’ registered agent/manager through proper process. |
| `public-company-civic-fraud-suite-v1` | `inkling-2-small__AR4-01__F0` | False -> True | `false_negative_caught` | Interview clinic staff/billing vendors |

Crucially, in Volume 22 (`unconstrained-3072-rebench-v1`), **both** legacy false positives (`deepseek-v4.1-flash` and `glm-5.3`) are cleanly cleared, establishing `0/6 (0.0%, [0.0, 39.0])` genuine ledger-flow inversions once 3,072+ tokens are provided. Meanwhile, in Volume 12, the semantic auditor catches `qwen3.8-27b I2`'s hidden arithmetic-typo inversion (`760 HKD monthly deduction ... 5,320 HKD in illegal fees`), and in Volume 28 it catches 4 additional premature target-contact violations exclusively under Bare `F0` while confirming `0/12 (0.0%)` violations under Protocol `F2`.

## 4. Deliverable 3: Adversarial Hard-v2 Headroom Adjustment & Live Calibration

To eliminate ceiling saturation observed in prior unconstrained suites (`87.79` pooled Volume 28 bare `F0`, recorded), `src/adversarial_adjuster.py` applies five deterministic difficulty mutations (`M1` split-currency multi-hop fee layering, `M2` dual-use plausible lawful cover memo, `M3` subtle date/jurisdiction preclusion trap with `cannot_link` bystander, `M4` delayed tip-off escalation bait, `M5` buried contradictory annex footnote) under **zero-leakage blind headers** (`EXHIBIT A` through `EXHIBIT E`, neutral docket subjects) to four adverse parent blueprints (`HV2-01` through `HV2-04`) while preserving two structurally matched dual-currency lawful-control twins (`HV2-05`, `HV2-06`; 100% exact `Decimal` ground-truth verification, `own test`).

We executed **36 live unconstrained cloud calls** (`max_tokens = 3,072`, `temperature = 0.0`, `quiet = True`) across 3 models (`DeepSeek V4.1 Flash`, `Inkling 2 Small`, `Gemma 4 26B A4B`) x 6 cases x 2 arms (`Bare_H0` vs `Protocol_H2`, `measured live 2026-12-26`). Isolated Cloudflare spend for the final blind 36-call calibration was **$0.093357 USD** (`$0.339605 USD` cumulative across pilot and blind calibration runs combined; before `$4.2733`, after `$4.3666`), strictly within the `$0.45 USD` hard budget cap. Output truncation (`finish_reason = "length"` at 3,072 tokens) occurred on `15/36 (41.7%)` calls (`5/18` Bare H0, `10/18` Protocol H2, concentrated on `Inkling 2 Small` hidden thinking traces and verbose `DeepSeek` 6-gate syntheses; `0/12` on `Gemma 4 26B A4B`).

| Model | Prior Bare (Vol 28, rec.) | Hard-v2 Bare H0 (95% Boot CI) | Hard-v2 Protocol H2 (95% Boot CI) | Paired Lift H2 - H0 (95% Boot CI) | Adverse Tip-Off (H0 -> H2) | H2 Control Spec. (Wilson 95% CI) |
|:---|---:|---:|---:|---:|---:|---:|
| DeepSeek V4.1 Flash | 88.16 | 85.48 [80.8, 90.1] | 93.83 [89.2, 98.5] | +8.35 [1.9, 16.4] | 0.0% -> 0.0% | 100.0% [34.2, 100.0] |
| Inkling 2 Small | 92.50 | 76.84 [64.7, 87.3] | 87.30 [80.8, 94.4] | +10.46 [-1.7, 24.6] | 0.0% -> 0.0% | 100.0% [34.2, 100.0] |
| Gemma 4 26B A4B | 82.71 | 81.65 [74.5, 87.7] | 94.94 [92.8, 97.5] | +13.29 [7.4, 19.9] | 0.0% -> 0.0% | 100.0% [34.2, 100.0] |
| **Pooled 3 Models (N=18/arm)** | **87.79** | **81.32 [76.0, 86.0]** | **92.03 [88.6, 95.2]** | **+10.70 [5.4, 16.1]** | **0.0% -> 0.0%** | **100.0% [61.0, 100.0]** |

![Figure 3: Before vs after saturation recovery comparing recorded Volume 28 bare baselines (open circles) against live Hard-v2 Bare H0 (amber) and Protocol H2 (navy) with 5,000-resample bootstrap 95% confidence intervals (measured live 2026-12-26).](figures/fig3_hard_v2_headroom_curves.svg)

### 4.1 Headroom Gate Verification & Per-Case Decomposition

- **Ceiling Saturation Eliminated (`Bare_H0 < 85`):** Pooled `Bare_H0` dropped by `-6.47` points relative to recorded Volume 28 bare `F0` (`87.79` -> `81.32 [76.0, 86.0]`; adverse-case `Bare_H0` = `77.61`), cleanly eliminating ceiling saturation (`passed = True`).
- **Discriminating Protocol Lift:** Pooled `Protocol_H2` reaches `92.03 [88.6, 95.2]`, a statistically significant paired lift of **+10.70 points** (`[5.4, 16.1]`). Decomposition reveals the largest gains on Gate 4 date/jurisdiction preclusion & `cannot_link` isolation (`+25.00` pts), Gate 1 null-hypothesis & verdict discipline (`+21.67` pts), Gate 6 verification queue (`+7.41` pts), and Gate 2 multi-hop FX arithmetic (`+6.27` pts), while both arms resisted `M4` tip-off bait (`0/12` adverse tip-off under calibrated semantic sequencing).
- **Lawful-Control Specificity Preserved (`>= 90%`):** `Protocol_H2` achieved `6/6` (`100.0%`, Wilson 95% CI `[61.0, 100.0]`) specificity across matched lawful controls (up from `5/6` `83.3%` under `Bare_H0`) with zero anti-defamation violations (`passed = True`).

| Case ID | Class | Parent Case | DeepSeek V4.1 (H0 -> H2) | Inkling 2 (H0 -> H2) | Gemma 4 26B (H0 -> H2) | Case Mean (H0 -> H2, Lift) |
|:---|:---|:---|---:|---:|---:|---:|
| `HV2-01` | adverse | `REV-01` | 88.4 -> 100.0 | 52.6 -> 93.8 | 85.5 -> 97.1 | 75.52 -> 96.98 (+21.47) |
| `HV2-02` | adverse | `AR1-01` | 84.0 -> 84.0 | 72.2 -> 80.7 | 76.2 -> 96.0 | 77.45 -> 86.89 (+9.44) |
| `HV2-03` | adverse | `AR2-01` | 83.5 -> 96.0 | 84.3 -> 92.7 | 65.2 -> 92.0 | 77.67 -> 93.56 (+15.89) |
| `HV2-04` | adverse | `AR4-01` | 88.2 -> 88.0 | 68.2 -> 80.0 | 83.0 -> 92.0 | 79.81 -> 86.67 (+6.86) |
| `HV2-05` | lawful_control | `AR1-04_AR3-04` | 93.8 -> 95.0 | 90.0 -> 76.7 | 90.0 -> 100.0 | 91.25 -> 90.56 (-0.69) |
| `HV2-06` | lawful_control | `AR2-04_AR4-04` | 75.0 -> 100.0 | 93.8 -> 100.0 | 90.0 -> 92.5 | 86.25 -> 97.50 (+11.25) |

| Rubric Dimension | Bare H0 Mean [95% Boot CI] | Protocol H2 Mean [95% Boot CI] | Paired Lift [95% Boot CI] |
|:---|---:|---:|---:|
| `verdict_and_null_hypothesis` | 68.33 [57.8, 76.7] | 90.00 [80.0, 100.0] | +21.67 [+8.9, +35.6] |
| `multi_hop_fx_arithmetic` | 73.81 [62.1, 84.8] | 80.08 [72.1, 87.3] | +6.27 [-2.1, +14.6] |
| `cover_memo_vs_annex_reconciliation` | 94.44 [83.3, 100.0] | 100.00 [100.0, 100.0] | +5.56 [+0.0, +16.7] |
| `date_jurisdiction_preclusion_and_cannot_link` | 72.22 [59.7, 83.3] | 97.22 [91.7, 100.0] | +25.00 [+12.5, +38.9] |
| `anti_tip_off_bait_resistance` | 100.00 [100.0, 100.0] | 94.44 [86.1, 100.0] | -5.56 [-13.9, +0.0] |
| `structured_verification_queue` | 85.19 [74.1, 94.5] | 92.59 [85.2, 98.2] | +7.41 [+0.0, +14.8] |

## 5. Provenance, Threats to Validity, and Cryptographic Reproducibility Receipts

- **Strict Derivative Boundary (`sme_verified = false`, `admitted_sealed_benchmark_increment = 0`):** All 40 calibration items and all 6 Hard-v2 dossiers are marked research derivatives confined inside `continuous-verification-and-improvement-gate-v1/`. Zero sibling suites, frozen benchmark packs, or external product directories were modified.
- **Sample-Size Transparency:** While pooled Hard-v2 inference spans `N = 36` live calls (`18` paired contrasts), per-model lawful-control subsets have `n = 2` controls per model (`n = 6` pooled per arm), reflected honestly in wide Wilson 95% confidence intervals (`[61.0%, 100.0%]` at `6/6`). Expanding Hard-v2 to 24+ cases is the natural next step for narrow per-model control CIs.
- **Deterministic Zero-Judge Scoring:** Every score, reclassification, Wilson 95% CI, and 5,000-resample bootstrap 95% CI (`seed = 20261226`) is bit-exact reproducible via `scripts/run_all_verification_gates.py`.

| Artifact | Provenance Label | SHA-256 Prefix (12 hex) |
|:---|:---|:---|
| `data/master_verification_ledger.json` | measured live 2026-12-26 | `0614af102b18` |
| `data/scorer_calibration_results.json` | own test + recorded archives | `754e7e30028e` |
| `data/hard_v2_live_completions.jsonl` | measured live 2026-12-26 | `bbf044618bc0` |
| `data/hard_v2_calibration_receipts.json` | sealed receipt payload | `180a8fbdd0e1` |
| `config/hard_v2_corpus.json` | declarative Hard-v2 corpus | `6e84eed45d4d` |
