# Model and Harness Evaluation Cards: PIU-Bench & OpenInvestigator (v1.1)

**Format Standard:** Mitchell et al. (2019), *Model Cards for Model Reporting* (ACM FAccT 2019; arXiv:1810.03993), extended to Agent Harnesses, Semantic Scorers, and Recurrent Sparse Architectures.
**Evaluation Window:** 2026-12-26 UTC | **Provenance:** Marked synthetic research derivatives (`sme_verified: false`, `admitted_sealed_benchmark_increment: 0`).
**Usable Confidence Threshold:** `70.0 / 100.0` (`NodeGrid` default, analog confidence bands).

---

## 1. Executive Summary of Core Empirical Findings

1. **Qwen 4 35B-A3B Leads 13-Model Live Leaderboard (`measured live`, Vol 25):** Evaluated live on Google Colab NVIDIA A100-40GB (`vLLM`, Apache-2.0 FP8 weights, `max_tokens = 3,072`, `reasoning_effort = off`), `Qwen/Qwen4-35B-A3B-FP8` claims **Rank #1 / 13** at **73.72 [70.09, 77.23]** (Bare `H0 76.04`, Guided `H2 90.62`, `100.0%` lawful specificity, `80.2%` 13x13 head-to-head win rate), surpassing `#2 DeepSeek V4.1 Flash` (`71.92`), `#3 GPT-OSS 120B` (`67.65`), and `#4 Qwen 3.8 27B` (`67.45`, `+6.27 pp` generational upgrade).
2. **Thinking-Mode Token-Budget Trap (`measured live`, Vols 22, 24, 25, 36):** Leaving chain-of-thought thinking active inside a shared `<= 3,072`-token ceiling collapses Qwen 4 Guided `H2` by **`-40.08 pp` (`90.62 -> 50.54`)** and drops overall score by `-13.48 pp` (`73.72 -> 60.24`). Similarly, `GLM-5.3` collapses to `0.00` at 420 tokens before recovering to `63.72` at `6,144` tokens, and `Inkling 2 Small` (which hits `100.00/100` on unconstrained H4/I2) exhausts `2,560` tokens in hidden reasoning on two Vol 36 skins.
3. **Structured Harnesses Outweigh Raw Model Size (`measured live`, Vols 11, 15, 17, 22, 28, 30, 31, 34, 35):**
   - Unconstrained `3,072`-token re-benchmark (Vol 22): Real SQLite **`H4` (`98.27`) > `H2` (`93.78`) > `H0` (`94.44`)** while using `28%` fewer tokens; truncation drops `70.0% -> 0.0%`.
   - 12-Industry Universal Transfer (Vol 17): Single domain-agnostic protocol `B2` lifts usable rate **`45.8% -> 95.8%`** (`+50.0 pp`, `24/24` pairs improved).
   - Public Companies, Civic Boards, TBML & Fraud (Vol 28): `F0 87.79 -> F2 97.69`; Non-Tip-Off Safety **`41.7% -> 91.7%`**.
   - Adversarial 4-Agent SUE/PEACE Arena (Vol 34): Premature Reveal **`66.7% -> 0.0%`**, Active-Target Post-Hoc Escape **`44.4% -> 0.0%`**, SUE Lock-In **`+59.33 pp`**.
   - Multimodal Forensics, `64K` Haystack & Inconclusive (Vol 35): Multimodal `61.2 -> 97.8`, `33K-68.9K` Mid/Late recall **`0% -> 100%`**, False Over-Accusation **`83.3% -> 0.0%`**.
4. **Context-Aware Semantic Scoring Eliminates Naive Regex False Positives (`own test` / `measured live`, Vol 32):** Replacing substring regexes with directional magnitude-role and clause-sequencing attribution raises gold calibration **`F1 38.1% -> 100.0%`** and drops **`FPR 70.0% -> 0.0%`**, while Hard-v2 restores headroom (`Bare 81.32 -> Protocol 92.03`).
5. **Recurrent Sparse Question Routing Saves Compute (`own test`, Vol 27):** `Looped-Q-MoE x Engram x PACER` (`A4`, 1,294 addressable experts) scores **`92.22 [87.22, 97.22]`** vs `27.15` for static `A1` while delivering **`94.18%`** active-expert compute savings relative to dense evaluation.

---

## 2. Thirteen-Model Live Leaderboard Card (Suite A, `measured live` 2026-12-26)

| Rank | Model | Overall [95% CI] | Bare H0 | Guided H2 | H2-H0 Lift | Lawful Spec. | H2H Win | Notes |
| :---: | :--- | ---: | ---: | ---: | ---: | ---: | ---: | :--- |
| #1 | `Qwen/Qwen4-35B-A3B-FP8` (Direct) | **73.72 [70.09, 77.23]** | 76.04 | 90.62 | +9.79 | 100.0% | 80.2% | Colab A100 vLLM (`effort=off`, `3,072` tok) |
| #2 | `deepseek-v4.1-flash-1214` | **71.92 [67.74, 75.80]** | 73.56 | 87.88 | +15.75 | 93.3% | 78.1% | Top Cloudflare API Pareto leader; `0/5` paraphrase flips (Vol 36) |
| #3 | `gpt-oss-120b` | 67.65 [61.72, 73.18] | 66.88 | 80.79 | +14.54 | 100.0% | 67.2% | Rebounds `+57.38` on unconstrained H2 (Vol 22) |
| #4 | `qwen3.8-27b` | 67.45 [63.68, 71.20] | 66.27 | 88.29 | +25.12 | 93.3% | 63.3% | Strong H2 responsiveness; trailed by Qwen 4 by `+6.27 pp` |
| #5 | `inkling-2-small` | 65.46 [58.92, 71.14] | 65.65 | 77.71 | +13.50 | 93.3% | 58.1% | `100.00/100` unconstrained H4/I2; watch hidden-thinking budget |
| #6 | `gemma-4-26b-a4b` | 61.85 [57.71, 66.61] | 59.37 | 75.00 | +12.50 | 83.3% | 47.7% | Ultra-low cost; paraphrase-stable yet temp-fragile (Vol 36) |
| #7 | `glm-4.7-flash` | 60.67 [55.85, 65.27] | 57.58 | 76.83 | +12.50 | 90.0% | 41.1% | Economical fast tier; needs protocol for secondary hinges |
| #8 | `gpt-oss-20b` | 59.96 [54.83, 65.28] | 53.64 | 74.92 | +20.96 | 66.7% | 45.3% | Fast open baseline; lowest bare overload rate (`75%`) |
| #9 | `sea-lion-v4-27b` | 59.65 [55.11, 64.54] | 54.88 | 75.75 | +28.91 | 73.3% | 43.2% | Strong SEA multilingual nuance |
| #10 | `mistral-small-3.1-24b` | 57.95 [52.37, 63.59] | 46.75 | 78.25 | +35.16 | 73.3% | 44.0% | Largest single-model H2 protocol lift (`+35.16`) |
| #11 | `llama-3.3-70b-fp8` | 55.83 [51.62, 60.39] | 48.92 | 74.92 | +26.62 | 63.3% | 32.3% | Dense 70B baseline anchor |
| #12 | `llama-4-scout-17b-16e` | 54.27 [50.18, 57.90] | 44.65 | 72.62 | +28.12 | 30.0% | 27.6% | Low bare lawful specificity (`30%`) |
| #13 | `glm-5.3` (Cramped Control) | 28.85 [17.31, 41.98] | 19.38 | 15.00 | -3.75 | 50.0% | 21.9% | Recovers to `63.72 [36.25, 86.53]` at `6,144` tok (Vol 24) |

---

## 3. Agent Harness, Prompt Architecture & Recurrent Routing Cards

### 3.1 Investigative Harness Progression (`H0` to `H7`, `OpenInvestigator`, `Looped-Q-MoE`)

| System / Tier | Core Intervention | Verified Empirical Result | Label |
| :--- | :--- | :--- | :--- |
| `H0 -> H2` | Guided forensic protocol & lawful-twin check | `+19.16 pp` pooled lift `[+12.32, +25.39]` across 12 models (Vol 11) | `measured live` |
| `H4` SQLite WAL | Durable state, deduped queue, stale-fact retraction | `98.27` vs `H2 93.78` and `H0 94.44` with `28%` fewer tokens (Vol 22) | `measured live` |
| `H5` Iterative RAG | 1,260-node 3-pass checklist lattice | `80.56 [75.21, 85.49]`; `61.11%` implicit discovery vs `44.44%` H0 (Vol 13) | `measured live` |
| `H7` Preclusion | 6-language adaptive inquiry & legal preclusion | `17/17` anti-fallacy retention; `0/32` preclusion violations (Vol 19) | `own test` |
| CLI Arena (Vol 15) | Protocol injection into OpenCode / Goose / Pi | OpenCode `25.00 -> 95.00`; Goose `50.00 -> 100.00` (`100%` spec.) | `measured live` |
| Vol 31 Prompt Diffs | 12 versioned `v1 -> v2` diffs (`ADJ-01..12`) | `P1 83.77 -> P2 91.55`; adverse `+14.42`; witness `<= 65w` `0% -> 100%` | `measured live` |
| Vol 34 SUE/PEACE | 5-pillar adversarial cross-examination harness | Premature reveal `66.7% -> 0.0%`; post-hoc escape `44.4% -> 0.0%` | `measured live` |
| Vol 35 Wave B M2 | Binary/XML/prosody probes + chunked index + abstention | Multimodal `61.2 -> 97.8`; 64K recall `0% -> 100%`; false over-accuse `0%` | `measured live` |
| Vol 27 Looped-Q-MoE | 1,294 sparse experts + O(1) Engram + PACER halting | `A4 92.22 [87.22, 97.22]` vs `A1 27.15`; `94.18%` dense compute saved | `own test` |

---

## 4. Known Failure Modes and Limitations

1. **Thinking-Mode Ceiling Truncation:** Shared output caps `<= 3,072` tokens truncate multi-step structured protocols whenever thinking mode is active (Vols 24, 25, 36). Always apply the Split Token Budget Rule.
2. **Temperature-Induced Verdict Drift:** Even paraphrase-stable models can exhibit stochastic verdict flips at elevated sampling temperatures (e.g., `Gemma 4 26B-A4B`: `0/5` paraphrase flips at `T = 0.0` vs `2/3` flips across `T = 0.0, 0.4, 0.7` in Vol 36). Keep investigative adjudication deterministic (`temperature = 0.0`).
3. **Causal Defect-Diagnosis Gap:** While frontier models pick gold over defective questions at `100.0%` in Vol 30, exact causal defect-mode taxonomy diagnosis sits at `81.1%` (`[71.8%, 87.9%]`).
4. **Human SME Calibration Boundary:** All synthetic benchmark items carry `sme_verified: false` and `admitted_sealed_benchmark_increment: 0`. Passing synthetic suites establishes a necessary diagnostic floor, not a replacement for qualified human SME validation.
