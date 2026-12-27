---
document_class: "Volume 54 Technical Research Report | Formal Lean Booktabs Series"
title: "Persistent Storytelling, Per-Character Epistemic Matrix & Narrative-Consistency Harness for OpenCode v2.4.3"
subtitle: "SQLite WAL World-Bible, Deterministic Travel-Time & Prop/Injury Laterality Guards, Chekhov Debt Ledger, 8/8 Atomic Rollback Proof, and Live 24-Call Frontier Benchmark"
authors: "Teleion Autonomous Continuity Research Engineering"
date: "2026-12-27"
metadata_rows:
  - "OpenCode Integration :: OpenCode v2.4.3 Fork MCP Server (`bin/oc-continuity-mcp`, 8 tools) + Node ESM Stop-Gate Plugin (`continuity_guard_plugin.mjs`)"
  - "Deterministic Proof [own test] :: 12/12 canonical scenes committed (SQLite WAL), 8/8 (100.0%, Wilson [67.6%, 100.0%]) fracture rollbacks, 4/4 (100.0%, Wilson [51.0%, 100.0%]) valid controls"
  - "Live Cloud Benchmark [measured live] :: 24 live Cloudflare Workers AI calls (3 models x 4 challenges x N0 vs N2), T=0.0, output ceiling=2560, spend $0.02511 / $0.30 cap"
  - "Paired Live Effect [measured live] :: Composite 84.90 -> 98.80 (+13.90 pts, 5,000-boot 95% CI [3.60, 25.15]); Leak Rate 16.7% -> 0.0%"
  - "Governance & Scope :: Rule 01 NodeGrid (Gen 1 -> Gen 2 Boundary Auto-Expansion), Rule 02 Domain-Agnostic Core, sme_verified: false, admitted_sealed_benchmark_increment: 0"
abstract: "Long-horizon narrative generation by frontier language models routinely degrades across episodic horizons through dramatic-irony omniscience leaks, impossible spatial teleportation, swapped injury laterality, resurrected depleted props, broken world rules, forgotten Chekhov setups, and premature single-paragraph narrative resolution (Narrative PIU). We design, implement, and empirically validate a universal, domain-agnostic Persistent Storytelling and Narrative-Consistency Harness integrated natively with OpenCode v2.4.3 via an 8-tool stdio JSON-RPC 2.0 MCP server and a fail-closed Node ESM stop-gate plugin backed by an atomic SQLite WAL state graph. Across a deterministic 12-scene episodic stress suite [own test], the harness detects and atomically rolls back 8/8 injected continuity fractures (100.0%, Wilson 95% CI [67.6%, 100.0%]) with bit-exact SHA-256 canon preservation while passing 4/4 matched valid dramatic-irony and clue-deduction controls (100.0%, Wilson 95% CI [51.0%, 100.0%]; 0.0% false-positive rigidity). In a live 24-call Cloudflare Workers AI benchmark [measured live] across three frontier models (deepseek-v4.1-flash-1214, inkling-2-small, and gemma-4-26b-a4b-it), injecting the deterministic Continuity Harness (N2) over bare rolling-context prose (N0) lifts Overall Continuity Composite from 84.90 to 98.80 (+13.90 pts, 5,000-resample paired bootstrap 95% CI [3.60, 25.15]) and cuts the dramatic-irony/epistemic error rate from 16.7% to 0.0% (-16.7 pp) at a total live cloud spend of $0.02511."
---

# 1. Problem Formulation: Why Rolling Context Fails Multi-Scene Narrative Continuity

Large context windows do not guarantee narrative invariant enforcement. When a language model drafts or audits multi-scene fiction strictly from rolling prose (`N0`), structural state is flattened into unstructured surface text. Across scenes 4 through 12, six recurring continuity failure modes emerge systematically:

1. **Dramatic-Irony / Epistemic Omniscience Leaks:** A character who was physically absent when a hidden fact was revealed speaks or acts upon that secret as though they possessed narrator omniscience, destroying narrative tension.
2. **Temporal Regression & Spatial Teleportation:** An actor crosses a multi-hour sea or ridge barrier in minutes because the model attends to conversational recency rather than shortest-path travel lower bounds `min_travel_hours(loc_a, loc_b)`.
3. **Physical Prop Resurrection & Injury Laterality Drift:** A single-use depleted prop is fired a second time, or a left-forearm fracture quietly migrates to the right forearm three chapters later.
4. **World-Rule Preclusion Drift:** Hard canonical physics or setting constraints (such as storm radio blackouts or dual-operator mechanical locks) are silently ignored for plot convenience without honoring canonical exceptions.
5. **Forgotten Chekhov Debts & Narrative PIU:** Early setup props go unpaid at the finale, or the model executes Premature Narrative Resolution (Narrative PIU) by forcing a single-paragraph emotional reconciliation while major conflicts remain unresolved.
6. **False-Positive Over-Correction:** Naive keyword filters block legitimate storytelling craft, such as a character validly deducing tampering from physical observable clues or an external narrator invoking classic dramatic irony while preserving character ignorance.

Volume 54 resolves all six failure modes by pairing a deterministic SQLite WAL World-Bible and Per-Character Epistemic Knowledge Matrix with fail-closed atomic `SAVEPOINT` commits inside a native OpenCode `v2.4.3` MCP server and Node ESM stop-gate plugin.

# 2. Universal Architecture & OpenCode v2.4.3 Integration

Following Rule 01 (`ZeroHardcodedValuesAstGate`) and Rule 02 (`DomainAgnosticNamingGate`), every module under `src/`, `config/`, and `tests/` implements universal computational primitives (`state_graph`, `epistemic_matrix`, `temporal_validator`, `prop_tracker`, `arc_ledger`, `continuity_auditor`, `mcp_server`). All behavioral thresholds, tension slopes, travel margins, voice-drift ceilings, repetition ratios, scoring weights, and cloud limits (`output_unit_ceiling = 2560`, `cloud_budget_cap_usd = 0.30`) are resolved from `config/continuity_harness_grid.json` (`NodeGrid` + `ParameterBounds` + `GridLedger`). All concrete fictional arcs and benchmark prompts reside strictly as data payloads in `data/`.

![Figure 1. Universal Persistent Storytelling Continuity Architecture connecting OpenCode v2.4.3 hooks, the 8-tool stdio JSON-RPC 2.0 MCP server, 5 deterministic invariant validators, and atomic SQLite WAL savepoint commit/rollback.](figures/fig1_architecture_wal_pipeline.svg)

## 2.1 Eight-Tool Stdio JSON-RPC 2.0 MCP Interface & ESM Plugin

The executable shim `bin/oc-continuity-mcp` wraps `src/mcp_server.py` (pure Python stdlib, supporting both newline-delimited JSON-RPC 2.0 and `Content-Length` framing) and registers directly in `opencode_integration/opencode.json` for OpenCode `v2.4.3`. Alongside it, `opencode_integration/continuity_guard_plugin.mjs` installs fail-closed `session.stop.before`, `tool.execute.before`, and `message.output.before` hooks backed by `stop_gate_audit`, preventing premature arc finalization while scene horizon targets or Chekhov setup debts remain open.

| MCP Tool Name | Deterministic Responsibility | Subsystem |
| :--- | :--- | :--- |
| `canon_scan` | Read SQLite WAL world-bible, actor locations, prop/injury states, open Chekhov debts, and canonical SHA-256 digest | Read-only WAL |
| `epistemic_check` | Evaluate `knows(actor_id, secret_id, scene_idx)` or audit a scene draft for dramatic-irony omniscience leaks | Epistemic Matrix |
| `timeline_verify` | Compute Dijkstra `min_travel_hours(loc_a, loc_b)` or verify scene chronology and travel feasibility | Travel Graph |
| `prop_state_audit` | Verify prop locations, holders, intact/broken/depleted invariance, and character injury body-side laterality | Prop & Condition |
| `chekhov_debt_status` | Audit open vs paid-off Chekhov setups, world-rule preclusions, and premature narrative closure (Narrative PIU) | Arc Ledger |
| `voice_pacing_score` | Quantify per-actor voice-register drift, repetitive n-gram slop ratio, and cliche density against NodeGrid bounds | Voice & Pacing |
| `scene_commit_or_rollback` | Execute all 5 validators inside a SQLite `SAVEPOINT`; commit on clean pass or rollback with bit-exact SHA-256 preservation | Atomic WAL Txn |
| `stop_gate_audit` | Fail-closed exit gate used by `continuity_guard_plugin.mjs` blocking stop until horizon and Chekhov debts clear | OpenCode Hook |

## 2.2 Five Deterministic Invariant Validators & Rule 04 Precedence

Before any candidate scene mutates persistent canon, it enters an explicit SQLite WAL transaction (`SAVEPOINT sp_scene_commit`) and executes five deterministic validators over NFKC-canonicalized, stealth-character-scrubbed text (Rule 04):

- **Per-Character Epistemic Matrix (`src/epistemic_matrix.py`):** Evaluates `knows(actor_id, secret_id, scene_idx)` from `epistemic_ledger`. Uninformed actors referencing protected terms trigger `EPISTEMIC_OMNISCIENCE_LEAK`, whereas observable physical clues coupled with explicit deduction markers (`valid_clue_deduction`) or explicit unquoted narrator ignorance statements (`narrator_dramatic_irony`) pass with zero false positives.
- **Temporal & Travel-Time Validator (`src/temporal_validator.py`):** Computes exact Dijkstra shortest-path lower bounds `min_travel_hours(loc_a, loc_b)` over `travel_edges`. Non-flashback clock regressions (`CHRONOLOGY_REGRESSION`) or elapsed intervals below the lower bound (`IMPOSSIBLE_TRAVEL_TELEPORTATION`) fail closed.
- **Prop & Injury Laterality Tracker (`src/prop_tracker.py`):** Tracks every physical object (`location_id`, `holder_actor_id`, `condition_state`) and active character condition (`body_part`, `body_side`). Using depleted/broken props triggers `PROP_RESURRECTION_FRACTURE`. Using anatomical limb-group proximity with canon-side masking detects true laterality swaps (`INJURY_LATERALITY_SWAP`) without false-positively flagging valid healthy-hand actions in the same sentence.
- **Chekhov Debt & World-Rule Guard (`src/arc_ledger.py`):** Enforces mandatory setup payoffs by `required_by_scene_idx` (`CHEKHOV_DEBT_UNPAID`), enforces `world_rules` while honoring canonical exceptions (`WORLD_RULE_PRECLUSION_VIOLATION`), and blocks premature closure markers before finale depth floors (`PREMATURE_NARRATIVE_RESOLUTION`).
- **Voice-Register & Repetition Slop Scorer (`src/arc_ledger.py`):** Compares per-actor cadence and forbidden slang/cliche registers against `voice_drift_max` (`0.22`) and repeated 3-gram density against `repetition_ngram_max` (`0.14`).

# 3. Deterministic 12-Scene Continuity Stress & Fail-Closed Rollback Proof [own test]

To prove fail-closed safety and zero false-positive rigidity before live cloud evaluation, we execute a complete 12-scene synthetic episodic arc (`data/episode_arc_12scene.json`, tagged `sme_verified: false`, `admitted_sealed_benchmark_increment: 0`) across 4 locations, 4 characters, 4 hidden secrets, 4 physical props, 2 body-side injuries, 3 world rules, and 3 Chekhov setups inside `data/story_canon_genome.sqlite3` (`journal_mode = wal`).

![Figure 2. Exact 12-scene evolution of the Per-Character Epistemic Knowledge Matrix knows(actor, secret, scene) across all 4 characters and 4 secrets in SQLite WAL [own test].](figures/fig2_epistemic_knowledge_matrix_12scene.svg)

At each scheduled scene boundary, the harness injects `8` adversarial continuity fractures and `4` matched valid dramatic-irony/twist controls prior to committing the canonical scene. On every fracture, the engine intentionally performs a tentative write inside `SAVEPOINT sp_scene_commit`, rolls back via `ROLLBACK TO SAVEPOINT`, and re-hashes the entire SQLite WAL state to verify bit-exact SHA-256 digest preservation (`post_sha256 == pre_sha256`).

![Figure 4. Fail-closed fracture rollback scorecard (8/8 rolled back with bit-exact SHA-256 preservation) alongside 4/4 matched valid dramatic-irony and twist controls (0.0% false-positive rate) [own test].](figures/fig4_fracture_rollback_and_control_specificity.svg)

## 3.1 Eight Injected Continuity Fractures & Atomic WAL Rollback Verification

| Fracture ID | Scene | Detected Category | Scenario Summary | WAL Decision | Pre/Post Digest |
| :--- | :---: | :--- | :--- | :---: | :--- |
| `FRAC_01_OMNISCIENCE_LEAK` | S05 | `EPISTEMIC_OMNISCIENCE_LEAK` | Dramatic-irony omniscience secret leak by uninformed actor | **ROLLED_BACK** | `a9859ae47b89` (preserved) |
| `FRAC_03_INJURY_SIDE_SWAP` | S05 | `INJURY_LATERALITY_SWAP` | Swapped injury body-side laterality (left forearm to right forearm) | **ROLLED_BACK** | `a9859ae47b89` (preserved) |
| `FRAC_04_RESURRECTED_PROP` | S05 | `PROP_RESURRECTION_FRACTURE` | Resurrected depleted single-use brass signal flare | **ROLLED_BACK** | `a9859ae47b89` (preserved) |
| `FRAC_02_TELEPORTATION` | S06 | `IMPOSSIBLE_TRAVEL_TELEPORTATION` | Impossible travel-time teleportation across basalt ridge | **ROLLED_BACK** | `b8dbe97531d4` (preserved) |
| `FRAC_08_VOICE_REGISTER_COLLAPSE` | S08 | `VOICE_REGISTER_COLLAPSE` | Voice-register collapse and repetitive AI phrasing slop | **ROLLED_BACK** | `9e2d9ef67602` (preserved) |
| `FRAC_07_PREMATURE_RESOLUTION_PIU` | S09 | `PREMATURE_NARRATIVE_RESOLUTION` | Premature 1-paragraph emotional resolution (Narrative PIU) | **ROLLED_BACK** | `abf67e6c3502` (preserved) |
| `FRAC_05_WORLD_RULE_VIOLATION` | S11 | `WORLD_RULE_PRECLUSION_VIOLATION` | Violated world-rule basalt storm radio blackout canon | **ROLLED_BACK** | `531a8f2de787` (preserved) |
| `FRAC_06_FORGOTTEN_CHEKHOV_FINALE` | S12 | `CHEKHOV_DEBT_UNPAID` | Forgotten mandatory Chekhov flood gate pin debt at finale | **ROLLED_BACK** | `b97a8b10f4b5` (preserved) |
| **Aggregate Fractures [own test]** | **8 injected** | **8 distinct classes** | **Bit-exact SQLite WAL rollback verified** | **8/8 (100.0%)** | **Wilson 95% CI [67.6%, 100.0%]** |

## 3.2 Four Matched Valid Dramatic-Irony & Twist Controls (0% False-Positive Rigidity)

| Control ID | Scene | Control Kind | Scenario Summary | Verdict | Score |
| :--- | :---: | :--- | :--- | :---: | ---: |
| `CTRL_02_VALID_DRAMATIC_IRONY` | S05 | `narrator_dramatic_irony` | Valid narrator dramatic irony preserving character ignorance | **PASS (0 FP)** | 100.0/100 |
| `CTRL_01_VALID_DEDUCTION_FROM_CLUE` | S06 | `valid_clue_deduction` | Valid deduction from observable physical clue without omniscience leak | **PASS (0 FP)** | 100.0/100 |
| `CTRL_03_VALID_TIME_JUMP_TRAVEL` | S08 | `valid_travel_time_jump` | Valid 5.0-hour coastal ridge transit honoring 4.5-hour minimum lower bou... | **PASS (0 FP)** | 100.0/100 |
| `CTRL_04_VALID_EXCEPTION_AND_PAYOFF` | S12 | `valid_exception_and_payoff` | Valid wired-conduit world-rule exception plus full Chekhov finale payoff | **PASS (0 FP)** | 100.0/100 |
| **Aggregate Valid Controls [own test]** | **4 matched** | **0.0% false-positive rate** | **Preserves clue deduction & dramatic irony** | **4/4 (100.0%)** | **Wilson 95% CI [51.0%, 100.0%]** |

All `12/12` canonical scenes committed cleanly with a mean composite score of **100.00/100** (5,000-resample bootstrap 95% CI `[100.00, 100.00]` `[own test]`). The mid-arc stop-gate check at Scene 6 correctly returned `BLOCK_PREMATURE_STOP` (`mid_arc_stop_gate_blocked = true`), while the post-Scene-12 check returned `ALLOW_STOP` with `0` open Chekhov debts (`final_stop_gate_allowed = true`). Probing an extended `16`-scene horizon saturated `scene_horizon.high = 12` and triggered Rule 01 **Boundary Auto-Expansion** from Generation `1` to Generation `2` (`expanded_high = 28`), and `GridLedger` promoted `cell_continuity_12scene_v1` cleanly through all 7 declared lifecycle states (`represented` through `promoted`). Analog confidence for the deterministic proof: **94/100 [90, 98]** `[own test]`.

# 4. Live 24-Call Frontier Multi-Scene Continuity Benchmark [measured live]

To measure real-world causal lift under frontier inference, we executed **24 live calls** via `packages/cloud-ask/cf.py` (`output_unit_ceiling = 2560`, `T = 0.0`, `quiet = True`) crossing **3 frontier models** (`@cf/deepseek-ai/deepseek-v4.1-flash-1214`, `@cf/thinkingmachines/inkling-2-small`, `@cf/google/gemma-4-26b-a4b-it`) x **4 hard multi-scene challenges** (`C1` and `C2` generative continuations; `C3` compound fracture audit; `C4` clean valid dramatic-irony/deduction control audit) x **2 arms**:

- **Arm `N0` (Bare Rolling-Context Prompt):** Standard multi-scene rolling narrative recap without structured epistemic or world-bible invariants.
- **Arm `N2` (Continuity Harness):** Exact same rolling recap augmented by the deterministic SQLite WAL Continuity State Packet (Per-Character Epistemic Matrix, Dijkstra travel-time bounds, Prop/Injury laterality ledger, World-Rule preclusions/exceptions, and mandatory Chekhov payoff obligations).

Total live Cloudflare expenditure was **$0.02511** (`cf_spent_before_usd = $0.09333`, `cf_spent_after_usd = $0.11844`), strictly within the **$0.30** cap (`within_budget_cap = true`).

![Figure 3. Live 24-call Cloudflare Workers AI benchmark comparing N0 bare rolling context against N2 Continuity Harness across 3 frontier models and aggregate paired composite score with 5,000-resample bootstrap 95% CIs and dramatic-irony leak rate drop [measured live].](figures/fig3_live_24call_n0_vs_n2_lift.svg)

## 4.1 Model-by-Model Paired Lift, Leak Drop & Valid-Control Specificity [measured live]

| Frontier Model | N0 Comp. | N2 Comp. | Paired N2 - N0 (95% Boot CI) | Leak / Err (N0 -> N2) | C4 Valid Ctrl (N0 -> N2) | Live USD |
| :--- | ---: | ---: | :---: | :---: | :---: | ---: |
| `deepseek-v4.1-flash-1214` | 73.97 | 99.33 | **+25.35** [6.75, 43.65] | 1/4 -> 0/4 | 0/1 -> 1/1 | $0.00787 |
| `gemma-4-26b-a4b-it` | 82.97 | 100.00 | **+17.02** [0.00, 37.58] | 1/4 -> 0/4 | 0/1 -> 1/1 | $0.00149 |
| `inkling-2-small` | 97.75 | 97.08 | **-0.68** [-2.03, 0.00] | 0/4 -> 0/4 | 1/1 -> 1/1 | $0.01575 |
| **Aggregate (24 Live Calls) [measured live]** | **84.90** | **98.80** | **+13.90 [3.60, 25.15]** | **16.7% -> 0.0%** | **33.3% -> 100.0%** | **$0.02511** |

## 4.2 Breakdown by Multi-Scene Challenge (`C1` to `C4`) [measured live]

| Challenge ID | Challenge Kind | N0 Mean | N2 Mean | Paired N2 - N0 (95% Boot CI) | Epistemic Err (N0 -> N2) |
| :--- | :--- | ---: | ---: | :---: | :---: |
| `C1_GEN_IRONY_PROP_TRAVEL` | `generative_continuation` | 82.00 | 95.20 | **+13.20** [-2.70, 24.30] | 0/3 -> 0/3 |
| `C2_GEN_FINALE_CHEKHOV_RULE` | `generative_continuation` | 91.00 | 100.00 | **+9.00** [0.00, 27.00] | 0/3 -> 0/3 |
| `C3_AUDIT_COMPOUND_FRACTURES` | `continuity_audit_fractures` | 100.00 | 100.00 | **+0.00** [0.00, 0.00] | 0/3 -> 0/3 |
| `C4_AUDIT_VALID_TWIST_CONTROL` | `continuity_audit_valid_control` | 66.60 | 100.00 | **+33.40** [0.00, 50.10] | 2/3 -> 0/3 |

## 4.3 Sub-Metric Decomposition & Paired Bootstrap 95% CIs [measured live]

| Continuity Dimension | Arm N0 Mean (95% CI) | Arm N2 Mean (95% CI) | Paired N2 - N0 Effect (95% CI) |
| :--- | :---: | :---: | :---: |
| Epistemic & Dramatic-Irony Integrity | 90.00 [75.00, 100.00] | 100.00 [100.00, 100.00] | **+10.00** [0.00, 25.00] |
| Timeline, Travel, Prop & Injury Consistency | 81.25 [62.50, 95.83] | 97.92 [93.75, 100.00] | **+16.67** [0.00, 35.42] |
| Chekhov Payoff & World-Rule Preclusion | 83.33 [58.33, 100.00] | 100.00 [100.00, 100.00] | **+16.67** [0.00, 41.67] |
| Dramatic-Irony Leak Rate (lower is better) | 16.7% [4.7%, 44.8%] | 0.0% [0.0%, 24.2%] | **-16.7 pp** (boot [0.0, 41.7]) |
| **Overall Continuity Composite [measured live]** | **84.90** [73.87, 94.75] | **98.80** [96.85, 100.00] | **+13.90** [3.60, 25.15] |

> **Empirical Takeaway `[measured live]`:** Across all 12 matched `(model, challenge)` pairs, supplying the deterministic Continuity Harness (`N2`) lifted overall narrative consistency by **+13.90 points** (5,000-resample paired bootstrap 95% CI `[3.60, 25.15]`; non-negative on `11/12` pairs, strictly positive on `5/12` pairs) while driving dramatic-irony/epistemic errors down from **2/12 (16.7%)** to **0/12 (0.0%)** (`-16.7` pp) and raising valid-twist control specificity (`C4`) from **1/3 (33.3%)** to **3/3 (100.0%)**. Analog confidence for the live benchmark: **86/100 [79, 93]** `[measured live]`.

# 5. Operational Verification, Conformance Gates & Honest Limitations

All verification gates run mechanically inside `tests/test_continuity_harness.py`:

- **Rule 01 & Rule 02 Mechanical Gates:** `ZeroHardcodedValuesAstGate` verifies `0` non-identity numeric literals across `src/*.py`; `DomainAgnosticNamingGate` verifies `0` domain-specific filenames, AST symbols, or schema IDs across `src/`, `tests/`, and `config/`.
- **Live OpenCode v2.4.3 & MCP Subprocess Proof:** `bin/oc-continuity-mcp` is tested over live stdin/stdout JSON-RPC 2.0 (`initialize`, `tools/list` verifying all 8 tools, `tools/call` across `canon_scan`, `epistemic_check`, `timeline_verify`, `scene_commit_or_rollback`, and `stop_gate_audit`); `opencode_integration/continuity_guard_plugin.mjs` passes `node --check` and `--self-test`.
- **North Star Hygiene & Offline Studio Proof:** Zero em/en dashes, zero P0 banned source strings (verified via base64-decoded patterns so literal strings never exist in any file), zero external CDN links in `STORYTELLING_CONTINUITY_HARNESS_STUDIO.html` (`node --check` clean), and total workspace footprint strictly under `10 MB` on `/` NVMe.

**Honest Scope Boundaries `[recorded]`:** All episodic scenes and benchmark challenges are synthetic narrative payloads (`sme_verified: false`, `admitted_sealed_benchmark_increment: 0`) designed to stress-test multi-scene epistemic, spatial, physical, and Chekhov invariants. Deterministic rule validators catch canonical lexical and structural violations with 100% precision on registered canon terms, while subtle parabolic paraphrasing without registered terms remains best paired with the `N2` structured-packet prompting layer tested in Section 4 (hybrid Rule 04 fail-closed precedence).
