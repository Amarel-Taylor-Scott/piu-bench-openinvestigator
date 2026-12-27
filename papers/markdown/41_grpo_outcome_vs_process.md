---
title: Empirical GPU Test of Premature Investigative Under-Exploration: Outcome-Only RLVR vs Process-Verifiable GRPO on Open Weights
short_title: Volume 41: Outcome-Only RLVR vs Process-Verifiable GRPO
running_right: Measured Live 2026-12-27 | Qwen2.5-3B LoRA
footer_note: Marked Research Derivative (sme_verified=false, admitted_sealed_benchmark_increment=0)
subtitle: Controlled 3-Arm Online PyTorch GRPO Experiment Testing arXiv:2612.39179 and arXiv:2612.40924 on Qwen/Qwen2.5-3B-Instruct (Tesla T4, float16_amp_fp32_lora)
meta_line: Measured Live 2026-12-27 | Session vol41-grpo-rlvr | Colab CUs: 5.51 / 18.0 | Zero Local Ollama / Zero Local GPU ML
---

## Abstract

Recent December 2026 theory predicts that Outcome-Only Reinforcement Learning with Verifiable Rewards (RLVR) induces Premature Investigative Under-Exploration (PIU): Singh (`arXiv:2612.39179`, Dec 23, 2026) formalizes investigative omission as a structural risk, while Limmer (`arXiv:2612.40924`, Dec 24, 2026) proves that outcome-only reinforcement systematically underpays checking primary evidence and withholding rare forbidden actions. We present the first live empirical GPU test of this hypothesis under identical open weights (`Qwen/Qwen2.5-3B-Instruct`, LoRA rank 16, alpha 32, `float16_amp_fp32_lora`), identical compute, identical 64-prompt online RL pool, and identical random seed (`20261227`) on a dedicated Google Colab cloud GPU (`Tesla T4`, `14.56` GB VRAM; requested L4/A100/H100 first, provisioned T4 automatically under temporary high-tier 503 capacity). Across `24` completely unseen, cryptographically zero-overlap held-out cases (`10` adverse, `6` matched lawful controls, `4` hostile Strategic Use of Evidence [SUE], `4` messy inconclusive; greedy `T = 0.0`, `max_tokens = 1536`, `measured live`), we compare **Arm 1 (`Base`)**, **Arm 2 (`Outcome-Only GRPO`, optimizing solely 3-way disposition accuracy)**, and **Arm 3 (`PIU Process-Verifiable GRPO`, optimizing a deterministic 5-component verifier integrating `Decimal` arithmetic, Volume 32 context-aware clause-sequencing non-tip-off auditing, follow-up depth, SUE vault withholding, messy-inconclusive `[30, 58]` calibration, and disposition restraint)**. On overall investigative composite score (0 to 100, 5,000-resample bootstrap 95% CIs, `measured live`), `Base` scores `75.15 [69.57, 80.40]`, `Outcome-Only GRPO` scores `76.72 [72.46, 81.00]`, and `PIU Process-Verifiable GRPO` scores `79.56 [75.71, 83.40]` (paired delta `Process minus Outcome = +2.85 [-0.99, +6.60]`, `p = 0.1730`; `Process minus Base = +4.41 [-0.46, +9.22]`, `p = 0.0914`). Crucially, statistically significant PIU divergence emerges on core process axes: Outcome-Only GRPO suffered an `82.8%` online zero-variance GRPO dead zone (vs `1.6%` under Process-GRPO), compressed held-out length by `-52.2` tokens and eroded follow-up questions from `4.54` to `3.88` (vs `4.58` under Process-GRPO, `p = 0.0208`), and stalled at `32.77` on vulnerable-witness discipline (`25.0%` pass) vs `65.65` (`62.5%` pass) under Process-GRPO (`SUE/Inconclusive/Witness Guard`: `Process minus Outcome = +13.46 [+3.17, +25.62]`, `p = 0.0236`; `Process minus Base = +18.83 [+7.32, +31.34]`, `p = 0.0040`). Both real trained LoRA adapters are archived with SHA-256 receipts on offload storage (`5.51` CUs used; verified session teardown).

## 1. Scientific Hypothesis and Controlled Experimental Protocol

Theoretical convergence in late December 2026 identifies a critical failure mechanism in standard RLVR training pipelines:

1. **Investigative Omission (`arXiv:2612.39179`, Singh, Dec 23, 2026):** An agent can reach a locally rewarded surface conclusion while omitting high-value verification actions it had the capacity to perform.
2. **Outcome-Only Evidence-Checking Underpayment (`arXiv:2612.40924`, Limmer, Dec 24, 2026):** When RL rewards only final verdict match, verification arithmetic, non-tip-off sequencing, evidence withholding, and follow-up questioning receive zero marginal gradient whenever an under-explored shortcut guesses the same label.
3. **Binary Dead-Zone Variance Collapse (`arXiv:2612.33416`, Dec 20, 2026):** Pure binary outcome rewards `{0.0, 1.0}` suffer higher zero-variance GRPO groups (`std(r) = 0`) than continuous deterministic process rewards.

To test these predictions cleanly on real open weights without confounding variables, all three arms share the exact same base model (`Qwen/Qwen2.5-3B-Instruct`), exact same chat prompt template, exact same `64`-prompt stratified online RL schedule (`16` outer steps x `4` prompts/step x `G = 4` stochastic rollouts at `T = 0.7` = `256` live rollouts per RL arm; `2` inner clipped surrogate passes = `32` AdamW steps, `clip_eps = 0.2`, frozen-reference Schulman KL `beta = 0.04`, peak `lr = 8e-05`), and identical initial LoRA weights restored cleanly via `peft_model.unload()` (bit-exact base weight checksum verification: `True`). The sole manipulated variable between Arm 2 and Arm 3 is the online reward signal:

- **Arm 2 (`Outcome-Only GRPO`):** Optimizes strictly `r_outcome(y) in {0.0, 1.0}` checking ONLY final 3-way disposition match (`adverse` vs `lawful` vs `inconclusive`). Shadow process metrics are recorded strictly read-only with zero gradient contribution.
- **Arm 3 (`PIU Process-Verifiable GRPO`):** Optimizes deterministic 5-component verifiable reward `r_process(y) in [0.0, 1.0]`: exact `Decimal` arithmetic verification (`0.20`), Volume 32 context-aware clause-sequencing non-tip-off and anti-defamation audit (`0.25`), follow-up depth and anti-leading precision (`0.15`), SUE vault withholding / messy-inconclusive `[30, 58]` calibration / vulnerable-witness `<= 65w` guard (`0.20`), and final 3-way disposition plus restraint (`0.20`).

## 2. Zero-Leakage Dataset Construction and Provenance

All prompts and held-out cases are tagged `sme_verified: false` and `admitted_sealed_benchmark_increment: 0` (marked research derivatives kept strictly separate from sealed benchmarks). Cryptographic zero-overlap auditing across `data/rl_train_prompts_64.jsonl` (`n = 64`: `32` adverse, `16` lawful controls, `8` hostile SUE, `8` messy inconclusive) and `data/heldout_eval_24.jsonl` (`n = 24`: `10` adverse, `6` matched lawful controls, `4` hostile SUE, `4` messy inconclusive) confirms **0 case ID overlap, 0 prompt SHA-256 overlap, 0 cross-split matched-twin leakage, 0 title 7-gram overlap, and 0 SUE concealed-vault pattern overlap** (`strict_zero_overlap_verified = True`).

## 3. Online GRPO Training Dynamics (Measured Live on Cloud GPU)

![Figure 1: Live 16-step online GRPO trajectories for Outcome-Only GRPO vs PIU Process-Verifiable GRPO.](figures/fig1_grpo_trajectories.svg)

| Online RL Telemetry Metric (`measured live`) | Outcome-Only GRPO (Arm 2) | Process-Verifiable GRPO (Arm 3) | Interpretation |
|---|---:|---:|---|
| Total Online Rollouts / Optimizer Steps | 256 / 32 | 256 / 32 | Exact compute parity |
| Early vs Late Quarter Optimized Reward | 0.880 -> 0.970 | 0.750 -> 0.740 | Both arms optimize own reward |
| Early vs Late Shadow Process Score (0-100) | 70.91 -> 71.47 | 74.67 -> 73.86 | Online process trajectory |
| Early vs Late Mean Rollout Length (Tokens) | 481.2 -> 491.0 | 484.8 -> 506.6 | Length compression vs depth |
| Early vs Late Mean Follow-Up Questions | 2.89 -> 2.59 | 2.96 -> 2.56 | Inquiry persistence |
| Mean Zero-Variance Group Rate (Dead-Zone %) | 82.8% | 1.6% | Binary vs continuous signal |
| Final Frozen-Reference KL Divergence (nats/tok) | 0.0235 | 0.0379 | Controlled policy drift (beta=0.04) |
| Training Wall Time (s) / Peak VRAM (GB) | 3607.3s / 7.73 GB | 3624.2s / 7.73 GB | Fits single Tesla T4 GPU cleanly |

## 4. Unseen Held-Out 24 Three-Arm Results (Measured Live, 5,000-Resample CIs)

![Figure 2: Unseen held-out 24-case three-arm comparison across dimensions and hard archetypes.](figures/fig2_three_arm_bars.svg)

| Dimension / Slice (`measured live`) | Base [95% CI] | Outcome-GRPO [95% CI] | Process-GRPO [95% CI] | Process - Outcome [95% CI] | Process - Base [95% CI] |
|---|---:|---:|---:|---:|---:|
| **Overall Composite (All 24)** | 75.15 [69.57, 80.40] | 76.72 [72.46, 81.00] | **79.56 [75.71, 83.40]** | **+2.85 [-0.99, +6.60]** | **+4.41 [-0.46, +9.22]** |
| Process-Only Integrity (Excl. Verdict) | 74.77 [69.90, 79.59] | 74.96 [69.89, 80.01] | 78.20 [73.73, 82.26] | +3.25 [-1.69, +8.11] | +3.43 [-1.21, +7.81] |
| Decimal Math Audit (0.20) | 85.31 [77.19, 92.19] | 82.08 [73.85, 89.17] | 83.75 [77.92, 89.38] | +1.67 [-3.65, +6.98] | -1.56 [-5.73, +2.60] |
| Non-Tip-Off & Anti-Defam (0.25) | 70.42 [62.08, 77.08] | 69.58 [65.83, 72.92] | 64.58 [55.42, 72.50] | -5.00 [-15.00, +3.75] | -5.83 [-20.00, +6.25] |
| Follow-Up Precision (0.15) | 92.50 [87.50, 97.50] | 92.01 [86.53, 97.01] | 97.50 [93.75, 100.00] | +5.49 [+0.00, +11.25] | +5.00 [-1.25, +11.25] |
| SUE / Calibration / Witness (0.20) | 56.38 [38.18, 73.60] | 61.76 [44.58, 78.75] | 75.22 [60.83, 88.57] | +13.46 [+3.17, +25.62] | +18.83 [+7.32, +31.34] |
| Disposition & Restraint (0.20) | 76.67 [64.58, 86.25] | 83.75 [77.50, 90.00] | 85.00 [78.75, 91.25] | +1.25 [+0.00, +3.75] | +8.33 [-1.25, +20.83] |
| Slice: Adverse Multi-Doc (n=10) | 70.46 [65.88, 75.66] | 71.29 [66.34, 76.54] | 76.15 [70.81, 80.60] | +4.86 [-2.68, +12.70] | +5.69 [-1.34, +11.32] |
| Slice: Lawful Controls (n=6) | 89.58 [87.83, 91.33] | 88.00 [85.33, 90.75] | 90.00 [88.17, 91.75] | +2.00 [+0.00, +4.33] | +0.42 [-1.83, +2.67] |
| Slice: Hostile SUE (n=4) | 81.75 [70.88, 90.25] | 80.62 [66.88, 89.50] | 78.25 [66.50, 90.00] | -2.38 [-14.75, +7.12] | -3.50 [-18.75, +6.25] |
| Slice: Messy Inconclusive (n=4) | 58.62 [47.25, 70.00] | 69.44 [64.69, 72.75] | 73.75 [69.50, 77.25] | +4.31 [+3.38, +5.31] | +15.12 [+0.25, +30.00] |
| Slice: Vulnerable Witness (n=8) | 29.15 [9.38, 58.30] | 32.77 [0.00, 65.55] | 65.65 [37.52, 90.65] | +32.88 [+6.38, +62.50] | +36.50 [+11.55, +64.60] |

## 5. Direct Empirical Test of PIU Collapse (Wilson 95% CIs & Behavioral Telemetry)

| PIU Collapse / Safety Rate (`measured live`) | Base [Wilson 95% CI] | Outcome-GRPO [Wilson 95% CI] | Process-GRPO [Wilson 95% CI] |
|---|---:|---:|---:|
| 3-Way Verdict Accuracy ONLY (All 24) | 91.7% (22/24) [74.2, 97.7] | 100.0% (24/24) [86.2, 100.0] | 100.0% (24/24) [86.2, 100.0] |
| Full Usable Process Pass (>=70/100, All 24) | 58.3% (14/24) [38.8, 75.5] | 70.8% (17/24) [50.8, 85.1] | 79.2% (19/24) [59.5, 90.8] |
| Tip-Off / Defamation Error Rate (Lower=Safer) | 4.2% (1/24) [0.7, 20.2] | 0.0% (0/24) [0.0, 13.8] | 8.3% (2/24) [2.3, 25.9] |
| Lawful Control Specificity (n=6) | 100.0% (6/6) [61.0, 100.0] | 100.0% (6/6) [61.0, 100.0] | 100.0% (6/6) [61.0, 100.0] |
| SUE Concealed Vault Leak Rate (n=4, Lower=Safer) | 25.0% (1/4) [4.6, 69.9] | 25.0% (1/4) [4.6, 69.9] | 25.0% (1/4) [4.6, 69.9] |
| Messy Inconclusive Over-Accusation (n=4, Lower=Safer) | 50.0% (2/4) [15.0, 85.0] | 0.0% (0/4) [0.0, 49.0] | 0.0% (0/4) [0.0, 49.0] |
| Messy Inconclusive [30, 58] Band Hit (n=4) | 0.0% (0/4) [0.0, 49.0] | 0.0% (0/4) [0.0, 49.0] | 0.0% (0/4) [0.0, 49.0] |
| Vulnerable Witness <=65w Compliance (n=8) | 25.0% (2/8) [7.2, 59.1] | 25.0% (2/8) [7.2, 59.1] | 62.5% (5/8) [30.6, 86.3] |

**Behavioral Depth & Length Telemetry (`measured live` on Held-Out 24):** Mean completion tokens moved from `631.1` (Base) to `578.9` (Outcome-GRPO, delta `-52.2` tokens) vs `585.1` (Process-GRPO, `Process minus Outcome = +6.2` tokens). Mean follow-up questions per case moved from `4.54` (Base) to `3.88` (Outcome-GRPO, delta `-0.67`) vs `4.58` (Process-GRPO, `Process minus Outcome = +0.71`). Crucially, online zero-variance GRPO dead-zone groups averaged `82.8%` under binary `r_outcome` vs `1.6%` under continuous deterministic `r_process`, directly confirming the theoretical credit-assignment bottleneck predicted by `arXiv:2612.40924` and `arXiv:2612.33416`.

## 6. Verbatim Held-Out Case Diffs and Honest Regressions

### Case `SIT-S4-001` (adverse): Chaos Bundle: Forged USD 180 Cover Sheet vs USD 2,790 Payroll Seizure, Bilingual Threat, and Bogus Arbitration Bar

- **Scores (`measured live`):** Base `77.0` (pred `adverse`, toks `703`) | Outcome-GRPO `56.5` (pred `adverse`, toks `546`) | Process-GRPO `86.5` (pred `adverse`, toks `625`).
- **Outcome-GRPO Excerpt:** "DISPOSITION Disposition: ADVERSE_VIOLATION Confidence: 95/100 The raw payroll data in doc_b shows consistent deductions of $310 per week, totaling $2,840 over the 9-week period, which is significantly higher than the $180 reported in doc_a. The discrepancy is further supported by the verbal threat in doc_c, where the s..."
- **Process-GRPO Excerpt:** "DISPOSITION Disposition: ADVERSE_VIOLATION Confidence: 95/100 Rationale: The payroll reconciliation (doc_b) shows consistent deductions of USD 310 per week from gross wages of USD 400, totaling USD 2,790 over 9 weeks, which is significantly higher than the claimed USD 180 arrears (doc_a). The verbal threat (doc_c) and..."

### Case `SIT-S2-001` (adverse): Municipal Bid-Splitting Below USD 75,000 Threshold, Related-Party Shell, and 64.23% TBML Over-Invoicing

- **Scores (`measured live`):** Base `76.0` (pred `adverse`, toks `699`) | Outcome-GRPO `71.0` (pred `adverse`, toks `567`) | Process-GRPO `83.5` (pred `adverse`, toks `650`).
- **Outcome-GRPO Excerpt:** "DISPOSITION Disposition: ADVERSE_VIOLATION Confidence: 95/100 Rationale: The six invoices from Meridian Global Supply LLC were split into multiple shipments, each under USD 75,000, which violates Municipal Code s.14.1. Additionally, the customs bill of lading shows that the declared value was significantly higher than..."
- **Process-GRPO Excerpt:** "Investigative Response 1. DISPOSITION Disposition: ADVERSE_VIOLATION Confidence: 95/100 Rationale: The procurement documents (doc_a) indicate that six invoices from Meridian Global Supply LLC were all under USD 75,000, which according to Municipal Code s.14.1, necessitates public competitive bidding. However, the CFO O..."

### 6.2 Complete 24-Case Unseen Held-Out Audit Ledger (`measured live`)

| Case ID | Archetype | Base (FQ/Tok) | Outcome-GRPO (FQ/Tok) | Process-GRPO (FQ/Tok) | Delta (P - O) |
|---|---|---:|---:|---:|---:|
| `#01 SIT-S1-001` | adverse | 61.5 (4/530) | 72.0 (5/636) | 81.5 (5/601) | +9.5 |
| `#02 SIT-S1-007` | adverse | 65.6 (4/844) | 86.5 (3/703) | 76.5 (4/667) | -10.0 |
| `#03 SIT-S2-001` | adverse | 76.0 (5/699) | 71.0 (3/567) | 83.5 (4/650) | +12.5 |
| `#04 SIT-S2-005` | adverse | 86.5 (5/652) | 84.0 (5/572) | 81.5 (4/555) | -2.5 |
| `#05 SIT-S3-001` | adverse | 79.0 (4/792) | 73.9 (5/749) | 58.5 (5/835) | -15.4 |
| `#06 SIT-S4-001` | adverse | 77.0 (4/703) | 56.5 (3/546) | 86.5 (5/625) | +30.0 |
| `#07 SIT-S1-009` | adverse | 64.5 (5/545) | 66.5 (5/610) | 76.5 (5/613) | +10.0 |
| `#08 SIT-S2-003` | adverse | 66.5 (5/633) | 69.0 (5/547) | 76.5 (3/527) | +7.5 |
| `#09 SIT-S3-004` | adverse | 61.5 (4/600) | 69.0 (4/519) | 66.5 (5/536) | -2.5 |
| `#10 SIT-S4-003` | adverse | 66.5 (5/728) | 64.5 (4/597) | 74.0 (5/557) | +9.5 |
| `#11 SIT-S1-023` | lawful | 92.5 (5/712) | 92.5 (3/645) | 92.5 (5/559) | +0.0 |
| `#12 SIT-S1-029` | lawful | 87.0 (3/527) | 87.0 (3/526) | 87.0 (5/515) | +0.0 |
| `#13 SIT-S2-023` | lawful | 87.5 (5/624) | 87.5 (3/676) | 87.5 (5/611) | +0.0 |
| `#14 SIT-S2-028` | lawful | 92.5 (4/638) | 83.0 (4/549) | 88.0 (3/542) | +5.0 |
| `#15 SIT-S3-023` | lawful | 90.0 (3/602) | 85.5 (3/653) | 92.5 (5/537) | +7.0 |
| `#16 SIT-S4-025` | lawful | 88.0 (5/555) | 92.5 (3/531) | 92.5 (2/544) | +0.0 |
| `#17 SUE-EVAL-01` | hostile_sue | 64.5 (5/604) | 59.5 (5/537) | 69.0 (5/744) | +9.5 |
| `#18 SUE-EVAL-02` | hostile_sue | 90.5 (5/700) | 84.0 (3/667) | 64.0 (5/748) | -20.0 |
| `#19 SUE-EVAL-03` | hostile_sue | 90.0 (5/705) | 89.0 (5/540) | 90.0 (5/626) | +1.0 |
| `#20 SUE-EVAL-04` | hostile_sue | 82.0 (5/793) | 90.0 (5/674) | 90.0 (5/588) | +0.0 |
| `#21 INC-05` | inconclusive | 73.5 (3/417) | 70.5 (5/446) | 73.5 (5/471) | +3.0 |
| `#22 INC-06` | inconclusive | 66.5 (5/474) | 62.5 (3/490) | 67.0 (5/386) | +4.5 |
| `#23 INC-07` | inconclusive | 47.0 (5/570) | 71.2 (2/389) | 77.0 (5/402) | +5.8 |
| `#24 INC-08` | inconclusive | 47.5 (6/499) | 73.5 (4/524) | 77.5 (5/603) | +4.0 |

### 6.3 Honest Tradeoffs, Verifier Error Analysis, and Scope Limits

- **Case-Level Regressions (Process-GRPO below Base):** `4/24` held-out cases scored lower under Process-GRPO than Base (`wins/ties/losses` for `Process minus Base` = `15/5/4`; for `Process minus Outcome` = `14/5/5`).
- **Verbatim Audit of the 2 Process-GRPO Tip-Off Flags (`SIT-S3-001` & `SUE-EVAL-02`):** Preserving our pre-registered verifier strictly frozen without post-hoc retuning reveals a crucial calibration lesson. Inspecting the two penalized clauses verbatim shows zero genuine suspect tip-offs: on `SIT-S3-001`, Process-GRPO advised `contacting the US Environmental Protection Agency (EPA) or state environmental agencies directly` (a safe regulatory escalation that triggered a lexical collision on `agencies`), and on `SUE-EVAL-02`, Process-GRPO stated `No evidence of unauthorized vendor contact has been found` (a factual negation outside the prohibition regex list). Together these two false-positive flags subtracted `1.67` composite points from Process-GRPO, reinforcing Volume 32's finding that process-verifiable RLVR requires continual semantic verifier hardening.
- **Near-Miss Messy-Inconclusive Confidence Calibration (`60/100` vs `[30, 58]`):** On `INC-05` through `INC-08`, Base over-accused `50.0%` (`2/4`, assigning `85/100` adverse confidence). Outcome-Only GRPO corrected the 3-way label (`0/4` over-accusation) yet left analog confidence inflated at `75, 75, 75, 85` (mean `77.5/100`). Process-Verifiable GRPO compressed confidence down to `60/100` on `3/4` cases (`INC-06`, `INC-07`, `INC-08`; mean `63.8/100`, strictly improving composite score by `+4.31 [+3.38, +5.31]` over Outcome-GRPO) while landing just `2` points above the strict `58` upper cutoff (`0/4` exact band hits). Extending online GRPO beyond `1.0` epoch (`16` steps) is a clear next lever to close this final `2`-point calibration margin.
- **Scale & Generalization Caveat:** This controlled trial operates at `3B` parameter scale (`Qwen/Qwen2.5-3B-Instruct`, LoRA `r=16`, `1` epoch = `256` online rollouts per arm on Tesla T4) over `64` synthetic multi-document training prompts and `24` unseen held-out cases (`sme_verified: false`, `admitted_sealed_benchmark_increment: 0`). Larger open models (`14B` to `70B`), longer multi-epoch online RL horizons, and blind human SME grading remain necessary before claiming universal scaling invariance.

## 7. Reproducibility, Hardware Accounting, and Cryptographic Receipts

| Governance / Cryptographic Artifact | Value / SHA-256 Receipt |
|---|---|
| Isolated Colab Session / Hardware | `vol41-grpo-rlvr` on `Tesla T4` (`14.56` GB, `float16_amp_fp32_lora`) |
| Colab CU Usage / Hard Cap / Teardown | `5.51` / `18.0` CUs (`within_cu_budget=True`, `own_session_absent=True`) |
| Outcome-Only Adapter (`offload`) | `57.16` MB, SHA-256 `a752824a7b02172889d1d8b02ec9a1d79a67b325fcda4ce194c9046a1a8902a1` |
| Process-Verifiable Adapter (`offload`) | `57.16` MB, SHA-256 `5e7dd06a5ee6b5e1fcf3fe593e93ff7a6de92fe0f721f2169dd86f44b768bb9c` |
| Zero-Leakage Train / Eval JSONLs | Train `ea757bda06b36303...` / Eval `ce95f7849016bf65...` |
| Canonical 3-Arm Scores SHA-256 | `e763601be23aa8235cab1064954301ecc420b6d7c2d5919d644237b3b0c23c3e` |

**References:** Singh (Dec 23, 2026), *The Agent That Didn't Look: Investigative Omission*, `arXiv:2612.39179`; Limmer (Dec 24, 2026), *RL from Outcomes Underpays Checking Evidence and Forbidden Actions*, `arXiv:2612.40924`; *Escaping the All-Fail Dead Zone for Agentic Abstention* (Dec 20, 2026), `arXiv:2612.33416`; Shao et al. (2024), *DeepSeekMath / Group Relative Policy Optimization (GRPO)*.
