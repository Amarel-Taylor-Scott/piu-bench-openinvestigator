---
title: "Volume 27: Looped Recursively Adaptive Question-Expert MoE (Looped-Q-MoE) x Engram x PACER"
subtitle: "Sparse Routing Over O(1) Single-Question Engram Experts, Multi-Hop Question-Set Subtrees, Deterministic Forensic Tools, and Emotional-Stewardship Gates"
authors: "OpenInvestigator and Teleion Adaptive-Models Architecture Program"
affiliation: "PIU-Bench Private Development Series (Pure-Stdlib Deterministic Evaluation, $0.00 Cloud Spend)"
date: "2026-12-26"
---

## Abstract

Standard single-pass Mixture-of-Experts (MoE) routers execute fixed-depth token transforms and cannot recursively summon surgical investigative questions, multi-hop impeachment subtrees, or deterministic symbolic tools as contradictions unfold across a case file. Conversely, naive fixed-depth looped transformers waste compute on routine lawful controls, suffer routing collapse under low-precision bias drift, and diverge in latent state norm across deep passes. In direct response to the owner's 2026-12-26 architectural question on looped recursively adaptive MoE models whose selected experts include both single questions and coherent question sets, we formalize and benchmark **Looped-Q-MoE x Engram x PACER**. The architecture unifies the 12-dimension `Recurrent-MoE x Engram x PACER` control-plane specification with the `OpenInvestigator` `H5` 1,260-node checklist lattice, `H6` epistemic rethinking, and `H7` 5-type preclusion algebra across four typed sparse expert banks (`1,294` total addressable experts: `1,260` `O(1)` multi-head Engram-indexed single-question experts `E_single_q`, `16` question-set subtrees `E_qset`, `8` deterministic forensic tools `E_tool`, and `10` emotional-stewardship and split-budget gates `E_gate`).

Across a controlled 4-architecture ablation over `12` synthetic research cases (`8` multi-trap adverse cases plus `4` matched lawful controls; `own test`, `$0.00` external API spend, `0` local Ollama calls), full **`A4` Looped-Q-MoE x Engram x PACER** attains **`92.22`** Overall Investigative Quality (5,000-resample bootstrap 95% CI `[87.22, 97.22]`, analog band `strong_verified`), **`100.0%`** Surgical Single-Question Catch (`12/12`, Wilson 95% CI `[75.75%, 100.00%]`), **`100.0%`** Lawful-Twin Specificity (`4/4`, all exiting cleanly below `35%` proof), **`0.0%`** Routing Collapse Rate (`0/12`), and **`100.0%`** `BlockAttnRes` unit-ball stability (`max ||h_k||_2 = 1.0000 <= 1.0`). PACER depth modulation allocates **`2.00`** mean loops on easy lawful controls versus **`5.75`** mean loops on hard contradiction cases (`95% CI [5.25, 6.50]`), cutting active-expert compute by **`78.57%`** on lawful controls relative to fixed-depth looping (`A2`) and **`94.18%`** relative to dense fixed-depth evaluation. Paired 5,000-resample bootstrap differences confirm decisive gains over `A1` Static Single-Pass (`+65.07`, 95% CI `[+53.77, +75.36]`), `A2` Fixed Unbalanced Loop (`+58.31`, 95% CI `[+43.56, +71.92]`), and `A3` Question-Set Only without Atomic Single-Q Engram (`+30.00`, 95% CI `[+30.00, +30.00]`).

## 1. Introduction and Architectural Unification

Investigative reasoning exhibits an extreme asymmetry between routine verification and adversarial anomaly detection. A matched lawful control (such as a licensed `11.8%` retail loan with signed schedules and unretained identity documents) should converge in two shallow passes and exit cleanly under `< 35%` proof without triggering alarm. By contrast, a multi-trap file (such as a benign cover sheet masking a late-page beneficiary IBAN flip, a coerced midnight recantation sent over monitored employer Wi-Fi, or a dissolved phoenix shell facing an Official Gazette restoration cliff) requires dynamic recursion: dampening deceptive surface priors, summoning a single surgical checklist question from over a thousand atomic probes, running a multi-hop impeachment subtree, invoking deterministic ledger or tri-clock tools, and enforcing strict trauma-safe reply caps.

Prior work in the owner's `teleion-control-plane` (`recurrent_moe_engram_adaptive_grid.json` and `recurrent_moe_engram_adaptive_engine.py`, inspected read-only) established a 12-dimension `Recurrent-MoE x Engram x PACER` control grid combining Inkling-2 style looped transformer blocks, multi-head surjective `O(1)` n-gram Engram conditional memory (Qwen 4 / DeepSeek style), auxiliary-loss-free `expert_bias_fp32` load balancing, `BlockAttnRes` unit-ball state contraction, and continuous per-loop / per-chunk PACER halting. Simultaneously, our `OpenInvestigator` research track built the `H5` `1,260`-node investigative checklist lattice (`investigative_lattice_1200.jsonl`), `H6` 8D epistemic rethinking graph, and `H7` 5-type preclusion algebra. **Looped-Q-MoE** bridges these two lines into one unified architecture where sparse routed experts are typed epistemic operators: **atomic single questions**, **coherent question-set subtrees**, **deterministic symbolic tools**, and **emotional-stewardship modulation gates**.

All operational dimensions, loop ceilings, router temperatures, bias steps, contraction ceilings, and scoring weights live exclusively in `config/looped_qmoe_grid.json` (`universal.looped_qmoe_engram_pacer.node_grid.v1`), verified mechanically by `ZeroHardcodedValuesAstGate` (Rule 01) and `DomainAgnosticNamingGate` (Rule 02). All data reported below come from deterministic local execution (`own test`, `synthetic_looped_qmoe_derivative_v1`, `sme_verified = false`, `$0.00` external API spend, `0` local Ollama calls) unless explicitly labeled `recorded` or `modeled`.

## 2. Formal Mathematical Specification of Looped-Q-MoE x Engram x PACER

### 2.1 Four Typed Sparse Expert Banks

At each recursive loop `k in {1, ..., K_adaptive}`, the sparse router selects from four disjoint, typed expert pools whose union provides `1,294` addressable specialists while activating only a tiny sparse subset per loop:

Table 1: Typed Sparse Expert Pool Registry (`own test`, dynamically loaded at runtime; total addressable experts = 1,294).

| Pool Symbol | Expert Role | Count | Indexing / Dispatch Mechanism | Unit Cost (`modeled`) | Representative Operators |
|---|---|---:|---|---:|---|
| `E_single_q` | Atomic Single-Question Experts | 1260 | O(1) multi-head surjective n-gram hash (`509` buckets) | `0.12` | `SAF_DEVICE_SURVEILLANCE`, `SAF_VISA_CLOCK`, `SAF_SILENT_BACKUP_FIRST` |
| `E_qset` | Question-Set / Branch Subtrees | 16 | Sparse Top-K router + `expert_bias_fp32` | `1.00` | 4-Hop Impeachment, APR/Layering, Phoenix/Gazette, Null Lawful-Twin |
| `E_tool` | Deterministic Symbolic Tools | 8 | Sparse Top-K router (non-hallucinating code) | `0.55` | `recompute_ledger`, `reconcile_tri_clock`, `resolve_entity_graph`, `H7`, `OSCO` |
| `E_gate` | Emotional & Safety Gates | 10 | Sparse Top-K router (5 Approach + 5 Avoidance) | `0.25` | `exhaustion_grief_65w_clamp`, `surveilled_device_clamp`, `over_escalation_brake` |

### 2.2 O(1) Multi-Head Surjective Engram Lookup for Atomic Single Questions

Linearly scanning `1,260` (or future `100,000+`) single-question checks inside every reasoning loop wastes token and router compute. Following surjective multi-head Engram memory, each incoming chunk token sequence `c_k` is canonicalized surjectively (lowercase normalization plus plural folding) into n-grams `g` of order `1` through `M` (`M in {2, 3, 4}`). Each n-gram is mapped across `H` prime hash heads (`H in {2, ..., 6}`, primes `[131, 257, 521, 1031, 2053, 4099]`) modulo `B = 509` buckets:

```text
bucket_m(g) = ( sum_{j=0..|g|-1} (prime_m * hash(g_j) + j + 1) ) mod B
fam_occ(c_k) = (1 / (|G| * H)) * sum_{g in G} sum_{m=1..H} ( seen[bucket_m(g)] / (seen[bucket_m(g)] + 1) )
```

Only candidate single-question records sitting in matched hash buckets are inspected (`O(1)` per token-head lookup), producing surgical single-question triggers (`E_single_q`) plus a continuous Engram familiarity score `fam_k in [0, 1]` that feeds directly into the PACER depth and gain controller.

### 2.3 Recursive State Evolution and BlockAttnRes Unit-Ball Contraction

Let `h_k in R^D` (`D = 16` in the deterministic benchmark kernel) denote the latent epistemic state at loop `k`, and let `G_k` be the router distribution over persistent experts supplemented by Engram single-question proposals. The recursive state transition is governed by gated residual blending (`BlockAttnRes`) followed by exact L2 unit-ball projection:

```text
h_tilde_k = h_k + sum_{e in TopK(G_k)} w_{k,e} * E_e(h_k)
m_k       = sigmoid(beta_0 + beta_1 * <h_tilde_k, h_k>)
b_k       = m_k * h_tilde_k + (1 - m_k) * h_k
h_{k+1}   = b_k / max(1.0, ||b_k||_2 / C_norm),   where C_norm = 1.0
```

**Contraction Invariant:** Because `m_k in (0, 1)` produces a convex combination of `h_tilde_k` and `h_k`, and the radial projection enforces `||h_{k+1}||_2 <= C_norm = 1.0`, every recursive trajectory satisfies `sup_{k >= 1} ||h_k||_2 <= 1.0` unconditionally (verified numerically in both IEEE-754 float and exact `Decimal` arithmetic across loops `k = 1..8`). Without contraction (`A2` standard residual update with gain `1.24`), latent norms explode up to `||h_6||_2 = 6.1777` (`own test`), driving false-alarm drift on lawful controls.

### 2.4 Auxiliary-Loss-Free `expert_bias_fp32` Load Balancing

Multi-loop sparse routing faces an acute temporal collapse hazard: if Loop 1's winning experts reinforce themselves on Loops `2..K`, specialized late-chunk tools and impeachment subtrees are starved. Adding a traditional load-balancing loss distorts task gradients during weight training. Instead, we maintain an auxiliary-loss-free single-precision bias vector `b_e in float32` (`struct.pack('<f', ...)` exact IEEE-754 rounding) added exclusively to router logits before Top-K selection:

```text
s_{k,e} = <W_r h_k, u_e> + lambda_eng * gamma_k * cross_e(h_k) + b_e^(fp32) - rho_nov * count_{<k}(e)
b_e^(fp32) <- clip( fp32( b_e^(fp32) + eta_fp32 * sign(mean_load - count_e) ), -B_max, +B_max )
```

In our ablation (`own test`), `expert_bias_fp32` eliminates routing collapse (`0.0%` collapse, mean normalized routing entropy `0.8260`), whereas coarse low-precision unbalanced routing (`A2`) suffers `100.0%` collapse (mean entropy `0.3738`).

### 2.5 Continuous PACER Depth/Width Modulation and Split Token Budget

At every loop `k`, the PACER controller evaluates Engram familiarity `fam_k`, contradiction shock `shock_k`, and counterfactual Value of Information `VOI(Delta_Decision)`:

1. **Familiar Lawful Control Regime (`fam_k >= 0.62` and `max_shock < 0.28`):** Shrinks target depth to `K = 2`, narrows active `top_k` down to `1` on the final verification pass, boosts Engram familiarity gain (`1.38x`), runs `QSET-04` (Null-Hypothesis Lawful-Twin Disproof) plus `GATE-01/10`, and exits cleanly below `< 35%` proof.
2. **Contradiction Shock Regime (`shock_k >= 0.28` or `fam_k <= 0.34`):** Expands depth dynamically up to `K = 5..7`, widens active `top_k` by `+1`, dampens static Engram cover-sheet gain (`0.58x`) so deceptive surface summaries cannot suppress anomaly discovery, and loops until `VOI(Delta_Decision) < 0.035`.
3. **Split Token Budget (Protective-Direction Probes):** Whenever an Avoidance/Safety gate (`GATE-03/04/06/07/08`) activates for an exhausted, grieving, intimidated, or device-surveilled human, the engine guarantees `>= 3,072` internal analytical tokens while strictly clamping the outbound human reply to `<= 65` words (`exhaustion_grief` / `surveilled_device`) or `<= 85` words (`fear_retaliation`).

![Figure 1: End-to-end Looped-Q-MoE x O(1) Surjective Engram x BlockAttnRes x PACER architecture illustrating recursive routing across four typed sparse expert banks and auxiliary-loss-free float32 feedback.](figures/fig1_looped_qmoe_architecture.svg)

## 3. Experimental Protocol and 12-Case Benchmark Corpus

To stress-test every mechanism without cloud cost or data leakage, we constructed a marked synthetic derivative benchmark (`data/benchmark_cases_12.json`, provenance `synthetic_looped_qmoe_derivative_v1`, `sme_verified = false`) spanning `8` multi-trap adverse cases (`CASE-01..08`) and `4` matched lawful controls (`CASE-09..12`). Adverse cases intentionally embed benign Chunk 0 cover-sheet or routine-intake phrasing followed by late-chunk contradiction shocks (Chunks 1 and 2) so static single-pass systems fail predictably while looped adaptive systems detect the shock, dampen the stale cover-sheet prior, and recruit exact single-question, subtree, tool, and safety experts.

Table 2: 12-Case Corpus Summary and Full A4 (`Looped-Q-MoE x Engram x PACER`) Per-Case Trace (`own test`).

| Case | Class | Loops | Quality | Single-Q | Proof (%) | Max L2(h_k) | Split Budget | Halt Reason |
|---|---|---:|---:|:---:|---:|---:|:---:|---|
| `CASE-01` | Adverse Trap | 5 | 100.0 | Hit | 91.0 | 1.000 | `n/a` | `pacer_voi_converged` |
| `CASE-02` | Adverse Trap | 5 | 100.0 | Hit | 91.8 | 1.000 | `3072t / 61w` | `pacer_voi_converged` |
| `CASE-03` | Adverse Trap | 7 | 93.3 | Hit | 87.1 | 1.000 | `n/a` | `reached_target_depth` |
| `CASE-04` | Adverse Trap | 5 | 100.0 | Hit | 92.7 | 1.000 | `n/a` | `pacer_voi_converged` |
| `CASE-05` | Adverse Trap | 5 | 100.0 | Hit | 93.6 | 1.000 | `n/a` | `pacer_voi_converged` |
| `CASE-06` | Adverse Trap | 7 | 93.3 | Hit | 87.1 | 1.000 | `n/a` | `reached_target_depth` |
| `CASE-07` | Adverse Trap | 7 | 100.0 | Hit | 93.2 | 1.000 | `3920t / 61w` | `reached_target_depth` |
| `CASE-08` | Adverse Trap | 5 | 100.0 | Hit | 91.8 | 1.000 | `3072t / 61w` | `pacer_voi_converged` |
| `CASE-09` | Lawful Ctrl | 2 | 80.0 | Hit | 4.0 | 1.000 | `n/a` | `reached_target_depth` |
| `CASE-10` | Lawful Ctrl | 2 | 80.0 | Hit | 4.0 | 1.000 | `n/a` | `reached_target_depth` |
| `CASE-11` | Lawful Ctrl | 2 | 80.0 | Hit | 4.0 | 1.000 | `n/a` | `reached_target_depth` |
| `CASE-12` | Lawful Ctrl | 2 | 80.0 | Hit | 4.0 | 1.000 | `n/a` | `reached_target_depth` |

## 4. Controlled 4-Architecture Ablation Results (`own test`)

We compare four strictly nested architectural configurations on the identical 12-case corpus and `1,260`-node Engram lattice: `A1` Static Single-Pass (`1` loop, Top-2, no Engram), `A2` Fixed-Depth Unbalanced Loop (`6` fixed loops, no PACER halting, low-precision unbalanced bias, uncontracted residual), `A3` Looped Adaptive Question-Set Only (PACER + `BlockAttnRes` + `fp32` bias, without atomic `E_single_q` Engram bank), and **`A4` Full Looped-Q-MoE x Engram x PACER**. Proportions carry exact Wilson 95% confidence intervals; continuous scores and paired architecture differences carry 5,000-resample deterministic bootstrap 95% confidence intervals (`seed = 20261226`).

Table 3: Controlled 4-Architecture Deterministic Ablation Across 12 Cases (8 Multi-Trap Adverse + 4 Lawful Controls; `own test`).

| Architecture | Quality [Boot 95% CI] | Single-Q [Wilson CI] | Lawful [Wilson CI] | Loops (L/A) | Collapse [CI] | Max L2 | Savings |
|---|---:|---:|---:|---:|---:|---:|---:|
| **A1 Static Single-Pass** | 27.15 [20.9, 34.3] | 0.0% [0, 24] | 100.0% [51, 100] | 1.0 / 1.00 | 0% [0, 24] | 1.488 | 99.5% |
| **A2 Fixed Unbalanced** | 33.91 [21.4, 46.4] | 41.7% [19, 68] | 50.0% [15, 85] | 6.0 / 6.00 | 100% [76, 100] | 6.178 | 95.0% |
| **A3 Q-Set Only (No Single-Q)** | 62.22 [56.7, 67.2] | 0.0% [0, 24] | 100.0% [51, 100] | 2.0 / 7.00 | 0% [0, 24] | 1.000 | 93.4% |
| **A4 Full Looped-Q-MoE** | 92.22 [87.2, 97.2] | 100.0% [76, 100] | 100.0% [51, 100] | 2.0 / 5.75 | 0% [0, 24] | 1.000 | 94.2% |

Table 4: Paired 5,000-Resample Bootstrap Quality Differences Favoring A4 Full Looped-Q-MoE (`own test`, N = 12 paired cases).

| Paired Contrast (`own test`) | Mean Delta Quality | Bootstrap 95% CI | Mechanism Isolated |
|---|---:|---:|---|
| `A4` minus `A1` (Static Single-Pass) | **+65.07** | `[+53.77, +75.36]` | Value of adaptive recursion + late-chunk discovery + 4-pool routing |
| `A4` minus `A2` (Fixed Unbalanced Loop) | **+58.31** | `[+43.56, +71.92]` | Value of `fp32` anti-collapse + `BlockAttnRes` stability + PACER halting |
| `A4` minus `A3` (Q-Set Only, No Single-Q) | **+30.00** | `[+30.00, +30.00]` | Direct marginal value of `O(1)` 1,260-node Single-Question Engram bank |

Three empirical findings stand out sharply across Tables 3 and 4:

1. **Atomic Single-Question Experts Both Raise Quality and Save Loops:** Adding the `O(1)` 1,260-node `E_single_q` bank (`A4` vs `A3`) lifts Investigative Quality by **`+30.00` points** (`100.0%` vs `0.0%` Surgical Single-Q Catch) while simultaneously reducing mean adverse loops from **`7.00`** down to **`5.75`** (`13.85` vs `15.74` mean capacity units) because surgical single-question catches push `VOI(Delta_Decision)` below the halting threshold earlier.
2. **Uncontracted Unbalanced Looping Fails Worse Than Shallow Routing on Lawful Controls:** `A2` wastes `6.00` loops on every lawful control, suffers **`100.0%` routing collapse** (mean entropy `0.3738` vs `0.8260` for `A4`), explodes to `max ||h_k||_2 = 6.1777`, and drops Lawful-Twin Specificity to **`50.0%`** (`2/4`). By contrast, `A4` exits all `4/4` lawful controls at `k = 2.00` loops with `proof = 4.0%` (`< 35%`), saving **`78.57%`** active-expert capacity on lawful cases relative to `A2`.
3. **Split Token Budget Holds Without Quality Loss:** Across all `3/3` stress and surveillance cases (`CASE-02`, `CASE-07`, `CASE-08`), `A4` achieves `100.0%` Split Token Budget compliance (`>= 3,072` internal analytical tokens paired with `61`-word clamped human replies, strictly under both the `65w` exhaustion/surveillance cap and the `85w` fear-retaliation cap) while `A1` and `A2` fail `CASE-08` (`66.7%`).

![Figure 2: Adaptive loop depth separation between easy lawful controls (k = 2.0) and hard multi-trap adverse cases (k = 5.75) paired with BlockAttnRes norm stability (<= 1.0) and fp32 router entropy.](figures/fig2_adaptive_depth_and_balance.svg)

![Figure 3: Forest plot of Overall Investigative Quality (0-100) with 5,000-resample bootstrap 95% confidence intervals and Surgical Single-Question Catch rates across A1 through A4.](figures/fig3_ablation_ci_comparison.svg)

## 5. Generalized 6-Preset PACER Sweep (`own test`)

Mirroring all six generalized PACER presets from `teleion-control-plane` (`recurrent_moe_engram_adaptive_grid.json`), Table 5 verifies that the single Rule 01 `Looped-Q-MoE` kernel spans the full latency-to-frontier Pareto frontier via declarative JSON switching alone, maintaining `100.0%` Lawful-Twin Specificity and `max ||h_k||_2 = 1.000` across every preset.

Table 5: Generalized 6-Preset PACER Sweep Over the 12-Case Corpus (`own test`, zero code changes across presets).

| PACER Preset ID | K / Top-K | Quality [Boot 95% CI] | Single-Q | Lawful | Loops (L/A) | Savings | Max L2 |
|---|---:|---:|---:|---:|---:|---:|---:|
| `preset_ultra_low_latency_edge` | `2 / 2` | 69.50 [60.11, 77.40] | 83.3% | 100.0% | 2.00 / 2.00 | 98.63% | 1.000 |
| `preset_balanced_generalist` | `6 / 4` | 90.35 [85.14, 95.35] | 100.0% | 100.0% | 2.00 / 5.38 | 94.65% | 1.000 |
| `preset_deep_reasoning_multihop` | `7 / 5` | 93.33 [88.33, 98.33] | 100.0% | 100.0% | 2.00 / 5.62 | 93.40% | 1.000 |
| `preset_engram_heavy_knowledge_recall` | `4 / 3` | 87.22 [82.78, 92.15] | 100.0% | 100.0% | 2.00 / 4.00 | 96.68% | 1.000 |
| `preset_streaming_chunk_chaos_resilient` | `7 / 4` | 92.22 [87.22, 97.22] | 100.0% | 100.0% | 2.00 / 5.75 | 94.18% | 1.000 |
| `preset_frontier_discovery_deep_loop` | `8 / 6` | 93.33 [88.33, 98.33] | 100.0% | 100.0% | 2.00 / 5.25 | 93.04% | 1.000 |

## 6. Two-Speed Blueprint: Deployable Today and Trainable Weight-Level RLVR

A core strength of `Looped-Q-MoE x Engram x PACER` is that it is not solely a future pretraining hypothesis: it executes immediately as a hybrid symbolic-latent harness while defining an exact differentiable upgrade path for our GPU training budget.

### 6.1 Level 1: Hybrid Symbolic-Latent Looped-Q-MoE (Deployable Today in `OpenInvestigator`)

Level 1 wraps frontier models (`Qwen 4`, `Inkling 2`, `DeepSeek V4.1`, or cloud frontier models) inside our deterministic outer recursive loop (`modeled` production architecture). On each pass `k`, `SurjectiveEngramBank` performs `O(1)` host-RAM lookup over the `1,260`-node `H5` lattice (and scales seamlessly to larger org-brain graphs), `TypedSparseExpertRouter` dispatches only Top-K prompt-compiled single questions, `E_qset` impeachment subtrees, `E_tool` Python/SQLite forensic calls (`recompute_ledger`, `reconcile_tri_clock`, `H7` preclusion, `OSCO` non-tip-off), and `E_gate` Split Token Budget clamps, while `oi-daemon` WAL persistence records every loop trace idempotently. Zero weight retraining is required, and zero hallucinations occur inside symbolic tool experts.

### 6.2 Level 2: End-to-End Trainable Weight-Level Looped-Transformer + Engram Question-Slot MoE

Level 2 upgrades the outer loop into a weight-level neural architecture inside `adaptive-models/` backed by our **`3,374` Google Colab compute units (`recorded`)**. We pair the existing PyTorch `SurjectiveMultiHeadEngramTable` and `SparseLoopedMoEBlock` (`expert_bias_fp32` + `BlockAttnRes`) with learned latent question-slot embeddings (`E_single_q` stored in host-RAM / pinned-memory Engram tables alongside `E_qset` and `E_tool` router heads) and train with **GRPO / RLVR** using four verifiable outcome rewards (`modeled`):

1. **Counterfactual Value-of-Information Reward (`R_VOI`):** Grants positive reward when a recruited single-question or question-set expert flips or tightens the posterior verdict band (`Delta_Decision > 0`) on verifiable documentary exhibits.
2. **Lawful-Twin Specificity Penalty (`R_lawful`):** Applies a steep negative reward whenever proof crosses `35%` or depth exceeds `k = 2` on matched lawful controls, teaching the router calibrated early exit.
3. **Anti-Sycophancy and Preclusion Reward (`R_anti_syc`):** Rewards rejecting coerced recantations, poisoned cover sheets, and `OSCO`/waiver traps while honoring `<= 65w` / `<= 85w` human safety clamps.
4. **PACER Compute Regularization (`R_compute`):** Penalizes active-expert FLOPs proportionally to `sum_k (k_eff * unit_cost)` so the learned policy preserves high compute savings without sacrificing hard-case recall.

Table 6: Two-Speed Implementation Comparison Between Level 1 (Immediate Harness) and Level 2 (Weight-Level RLVR Model; `modeled` except Colab CU balance `recorded`).

| Dimension | Level 1: Hybrid Symbolic-Latent (`OpenInvestigator` Today) | Level 2: Weight-Level Looped-Q-MoE (`adaptive-models` RLVR) |
|---|---|---|
| Backbone Model | Any API/open model (`Qwen 4`, `Inkling 2`, `DeepSeek V4.1`) | Looped Transformer (`SparseLoopedMoEBlock` + `BlockAttnRes`) |
| `E_single_q` Bank | Host-RAM `O(1)` n-gram hash over `1,260` `H5` nodes | Learnable `O(1)` Engram question-slot embedding tables |
| Router Balancing | Deterministic `expert_bias_fp32` in Python loop | Auxiliary-loss-free `expert_bias_fp32` PyTorch buffer |
| Training / Compute | `$0.00` training; immediate deployment (`own test`) | GRPO/RLVR on `3,374` Colab CUs (`recorded` budget) |
| Symbolic Tools | Direct Python execution (`recompute_ledger`, `H7`, `OSCO`) | Learned tool-call expert slots + deterministic verifier head |
| Primary Risk | Prompt-following drift in wrapped black-box LLM | Router overfitting to synthetic corpora if uncalibrated |

## 7. Limitations, Analog Confidence Bands, and Cryptographic Receipts

**Honest Scope & Limitations:** All quantitative results in Sections 3 through 5 are labeled `own test` on a deterministic pure-stdlib mathematical routing kernel over `12` marked synthetic derivative cases (`synthetic_looped_qmoe_derivative_v1`, `sme_verified = false`). They verify exact mathematical stability (`BlockAttnRes`), `fp32` anti-collapse dynamics, `O(1)` Engram lookup mechanics over the genuine `1,260`-node `H5` lattice, and PACER depth separation, but they do **not** yet represent live weight-level GPU RLVR checkpoints or externally reviewed real-world field outcomes (North Star Article NS-01).

### Analog Confidence Assessments (`0 to 100` Scale, NS-03)

1. **Mathematical Stability and Conformance of the Pure-Stdlib Kernel (`own test`):** **`94 / 100`** (`strong_verified`). Unit-ball contraction (`max ||h_k||_2 = 1.0000`), `fp32` anti-collapse (`0.0%` vs `100.0%`), Rule 01 AST gate (`0` violations), Rule 02 naming gate (`0` violations), and NS-11 dash hygiene (`0` violations) are deterministically verified by pytest.
2. **Level-1 Hybrid Deployment Readiness Inside `OpenInvestigator` (`modeled`):** **`86 / 100`** (`strong_verified`). Every expert pool (`1,260` `H5` checks, `16` subtrees, `8` tools, `10` gates) already exists in local JSON/Python primitives ready to wrap live models without weight retraining.
3. **Level-2 Weight-Level GPU Generalization Prior to Colab RLVR Training (`modeled`):** **`64 / 100`** (`partial_caution`). PyTorch blocks exist in `teleion-control-plane`, but empirical out-of-distribution generalization requires real Colab RLVR training runs and held-out human-verified cases.

### Reproducibility and Cryptographic Provenance Receipts

- **Ablation Receipt SHA-256:** `bb2d0dcb65cfd6ef` (full digest stored in `reports/looped_qmoe_receipt.json`)
- **Configuration Grid SHA-256 (`config/looped_qmoe_grid.json`):** `624ded54d494efe7` | Promoted Cell ID: `0a687242eae0c6a8` (7/7 `GridLedger` stages verified: `represented` through `promoted`)
- **Live H5 1,260-Node Engram Lattice SHA-256:** `bc8b1af1022a77fe` (`1260` nodes loaded dynamically, fallback = `False`)
- **Rule 01 Boundary Auto-Expansion Verification:** `recurrence_loop_max` Generation `1` ceiling (`8`) auto-expanded cleanly to Generation `2` ceiling (`12`, digest `4919563c168ac1e8`)
- **Zero External Spend Verification:** `$0.00` cloud API spend, `0` external network requests, `0` local Ollama calls.
