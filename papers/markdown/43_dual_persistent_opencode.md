---
title: "Unified Dual-Mode Persistent OpenCode v2.4.3 Fork Orchestrator: 100-Tick Unattended Endurance, 5-Fault SIGKILL WAL Recovery, and Anti-Premature-Stopping Proof"
subtitle: "Compiling Persistent Forensic Investigation (Mode A) and Persistent 3D/Software Craft Refinement (Mode B) onto One Fail-Closed Universal State Machine"
authors: "OpenInvestigator & OpenImprover Systems Architecture Program (PIU-Bench Private Research Series)"
affiliation: "Marked Research Derivative (admitted_sealed_benchmark_increment = 0) | Local Verification + Lightweight Cloudflare Workers AI"
date: "2026-12-27"
---

## Abstract

Autonomous coding and investigation agents routinely fail from the same structural defect under two different names: **Premature Investigative Under-Exploration (PIU)** when an investigator terminates after a surface-level summary while contradictions and preclusion gates remain unresolved, and **Gen-1 Slop-Stopping** when a 3D or software builder terminates at an unlit graybox prototype before material, lighting, mechanical, or test convergence. This Volume 43 engineering report builds and verifies a **Unified Dual-Mode Persistent OpenCode v2.4.3 Fork Orchestrator** compiling both `OpenInvestigator-Continuous` (Mode A) and `OpenImprover-Continuous` (Mode B) onto one identical 10-stage fail-closed state machine backed by configurable N-tier SQLite Write-Ahead Log (WAL) persistence (`N = 5` default; `N = 2..12` JSON-configurable with zero code edits). Across **`100` unattended continuous ticks (`own test`, measured live locally)** (`50` Mode A + `50` Mode B, `0` duplicate ticks, Wilson 95% CI `[96.3%, 100.0%]`), Mode A converges monotonically from Bare 1-Tick `39.65/100` to `98.67/100` (5,000-resample bootstrap 95% CI `[97.46, 99.43]`, `12/12` nodes verified), and Mode B converges monotonically from `38.42/100` to `99.13/100` (bootstrap 95% CI `[98.68, 99.50]`, `12/12` nodes verified) with `0` oscillation regressions. Under **`5` real OS `SIGKILL` crash injections (`measured live`)**, WAL replay recovers in a mean of **`13.52 ms`** (bootstrap 95% CI `[9.76, 16.82] ms`) with **`5/5` (`100.0%`, Wilson 95% CI `[56.6%, 100.0%]`)** promoted state parity and `0` dirty rows. Under **`8` injected regressive/toxic mutations**, **`8/8` (`100.0%`, Wilson 95% CI `[67.6%, 100.0%]`)** execute bit-exact `T2` snapshot rollback and permanently block **`8/8`** re-proposals via the `T4` rejection ledger. Live integration is verified against real `opencode v2.4.3` (`workspace/.local/bin/opencode`), live `bin/oc-dual-mcp` JSON-RPC 2.0 stdio transport (`438.39 ms`), Node plugin hooks, 4 drop-in workspace profiles, and **`8` live Cloudflare Workers AI trials (`measured live`, total spend `$0.004277` <= `$0.20`)** showing a **`+75.0`-point** persistence lift (`25.0` Bare -> `100.0` Persistent Anti-Stop+Ledger).

## 1. Unified Architecture: One State Machine for Inquiry and Craft

Both investigative forensics (Mode A: source records, claims, contradictions, preclusion gates, witness corroboration) and iterative 3D/software refinement (Mode B: silhouette meshes, bevels, PBR albedo/roughness/normal channels, three-point lighting, frame-time budgets, interaction polish) share an isomorphic computational structure: a typed node graph evaluated by a multi-axis critic under hard invariants, updated via snapshot-guarded mutations, and gated against premature stopping. Rather than maintaining forked orchestrators, `src/orchestrator_kernel.py` compiles both mode profiles (`config/mode_profiles_catalog.json`) onto one identical 10-stage loop: `SCAN -> CRITICIZE -> RANK_WEAKEST_NODE -> CHECK_REJECTION_LEDGER -> PROPOSE_AND_SNAPSHOT -> APPLY -> VERIFY_OR_ROLLBACK -> PERSIST_WAL -> ANTI_STOP_GATE -> RECURSE`.

![Figure 1: Unified 10-stage persistent state machine compiling Mode A (Epistemic Inquiry) and Mode B (Spatial Craft) onto configurable N-tier SQLite WAL persistence.](figures/fig1_unified_state_machine_and_ntier_wal.svg)

### 1.1 Configurable N-Tier SQLite WAL Persistence (N = 2 to 12, Zero Code Edits)

All operational parameters, cycle ceilings, rollback bounds, convergence floors, and tier topologies are governed externally by `config/dual_harness_grid.json` (`NodeGrid`, `ParameterBounds`, `GridLedger`, and Rule 01 Boundary Auto-Expansion). The default `N = 5` stack (`T0_active_working_tick` -> `T1_priority_node_queue` -> `T2_verified_snapshots` -> `T3_promoted_vault` -> `T4_rejection_and_backlog`) executes under SQLite `PRAGMA journal_mode = WAL` and `PRAGMA synchronous = FULL`. To prove zero hardcoded tier topology, `src/endurance_runner.py` dynamically initializes and verifies `N = 2`, `N = 5`, `N = 7`, and `N = 12` SQLite WAL databases directly from JSON definitions (`4/4` passed, `own test`).

| Preset ID | Configured Tiers (N) | SQLite Registered Tiers | Journal Mode | Snapshot Digest Prefix | Zero Code Edits |
| :--- | ---: | ---: | :---: | :--- | :---: |
| `minimal_2tier` | 2 | 2 | `wal` | `63747c8407129673` | PASS |
| `default_5tier` | 5 | 5 | `wal` | `027986ffebed3d5b` | PASS |
| `custom_7tier_zero_code_edit` | 7 | 7 | `wal` | `4ac232be0b1af12b` | PASS |
| `custom_12tier_upper_bound` | 12 | 12 | `wal` | `12f70734a6318698` | PASS |

During execution, Rule 01 Boundary Auto-Expansion detected empirical saturation on `endurance_cycles_per_mode` (observed `50` == generation `1` upper bound `50`) and emitted generation `2` with expanded upper bound `60` (`recorded`). The `GridLedger` transitioned cell `cell_dual_5tier_50cycle_v1` monotonically through all 7 declared states: `represented -> applicable -> proposed -> dispatched -> evaluated -> verified -> promoted`.

## 2. 100-Tick Unattended Endurance Proof (Bare vs Fixed-5 vs Persistent-50)

To isolate the quantitative value of convergence-gated persistence over premature stopping, we execute identical starting graphs across three regimes on both Mode A and Mode B (`own test`, measured live locally, `$0.00` compute spend): (1) **Bare 1-Tick Stop** (allowing immediate `session.idle` after tick 1), (2) **Fixed 5-Tick Cap** (arbitrary fixed budget stopping at tick 5 regardless of verification state), and (3) **Persistent Convergence-Gated Fork (50 Ticks)** under active `SIGKILL` crash injection and toxic mutation stress.

| Mode & Execution Arm (own test) | Ticks | Mean Quality (0-100) | 5,000-Resample Boot 95% CI | Min Node | Verified Nodes (Wilson 95% CI) | Open Backlog | Oscillations |
| :--- | ---: | ---: | :---: | ---: | :---: | ---: | ---: |
| Mode A: Bare 1-Tick Stop (PIU) | 1 | 39.65 | [35.83, 43.83] | 29.00 | 0/12 (0.0%, [0.0%, 24.2%]) | 33 | 0 |
| Mode A: Fixed 5-Tick Cap | 5 | 47.38 | [43.27, 51.36] | 36.00 | 0/12 (0.0%, [0.0%, 24.2%]) | 29 | 0 |
| **Mode A: Persistent 50-Tick Fork** | **50** | **98.67** | **[97.46, 99.43]** | **93.28** | **12/12 (100.0%, [75.8%, 100.0%])** | **0** | **0** |
| Mode B: Bare 1-Tick Stop (Slop) | 1 | 38.42 | [34.58, 42.25] | 28.00 | 0/12 (0.0%, [0.0%, 24.2%]) | 33 | 0 |
| Mode B: Fixed 5-Tick Cap | 5 | 46.30 | [42.20, 50.27] | 36.00 | 0/12 (0.0%, [0.0%, 24.2%]) | 29 | 0 |
| **Mode B: Persistent 50-Tick Fork** | **50** | **99.13** | **[98.68, 99.50]** | **97.41** | **12/12 (100.0%, [75.8%, 100.0%])** | **0** | **0** |

Both Mode A (`+59.02` vs Bare, `+51.29` vs Fixed-5) and Mode B (`+60.71` vs Bare, `+52.83` vs Fixed-5) crossed full stability-window convergence at Tick `39` (Mode A) and Tick `39` (Mode B) while the fail-closed Anti-Stop Gate intercepted **`76`** premature exit transitions prior to convergence. Per-tick end-to-end execution latency across all 100 WAL-committed ticks averaged `19.26 ms` (5,000-resample bootstrap 95% CI `[13.79, 25.94] ms`).

![Figure 2: 50-cycle monotonic convergence trajectories for Mode A and Mode B comparing Bare 1-tick, Fixed 5-tick, and Persistent 50-tick execution with SIGKILL crash and toxic rollback markers.](figures/fig2_50cycle_dual_convergence_curves.svg)

## 3. Real OS SIGKILL Crash Recovery and 8/8 Toxic Mutation Rollback

To test genuine durability rather than in-memory exception handling, `src/fault_injector.py` spawns real child Python worker subprocesses holding live SQLite WAL transactions against the active endurance database, waits for transaction lock acquisition, and delivers a real OS `SIGKILL` (`os.kill(pid, signal.SIGKILL)`, exit status `-9`). Three faults inject uncommitted dirty rows before `COMMIT` (`pre_commit_uncommitted_write`), and two faults strike immediately after WAL `COMMIT` prior to checkpoint truncation (`post_commit_pre_checkpoint`). The orchestrator cold-reopens SQLite WAL, replays the latest durable tick, verifies zero dirty rows, checks bit-exact SHA-256 chain digest parity, and resumes with zero duplicate tick executions.

| Fault ID (`measured live`) | Mode | Tick | Phase | Recovery Latency (ms) | Dirty Rows | Promoted Parity | Chain Parity |
| :--- | :---: | ---: | :--- | ---: | ---: | :---: | :---: |
| `FAULT_01_MODE_A_PRE_COMMIT_SIGKILL` | Mode A | 9 | `pre_commit_uncommitted_write` | 15.87 | 0 | 8==8 | PASS |
| `FAULT_02_MODE_A_POST_COMMIT_SIGKILL` | Mode A | 24 | `post_commit_pre_checkpoint` | 18.27 | 0 | 22==22 | PASS |
| `FAULT_03_MODE_A_LATE_CONVERGENCE_SIGKILL` | Mode A | 41 | `pre_commit_uncommitted_write` | 15.84 | 0 | 37==37 | PASS |
| `FAULT_04_MODE_B_PRE_COMMIT_SIGKILL` | Mode B | 13 | `pre_commit_uncommitted_write` | 10.40 | 0 | 12==12 | PASS |
| `FAULT_05_MODE_B_POST_COMMIT_SIGKILL` | Mode B | 36 | `post_commit_pre_checkpoint` | 7.21 | 0 | 33==33 | PASS |

Across all `5` real `SIGKILL` injections (`5/5 = 100.0%`, Wilson 95% CI `[56.6%, 100.0%]`), mean cold WAL recovery latency measured **`13.52 ms`** (bootstrap 95% CI `[9.76, 16.82] ms`, range `7.21 ms` to `18.27 ms`), with `0` dirty rows and `0` duplicate ticks.

### 3.1 Fail-Closed T2 Rollback and Permanent T4 Rejection Ledger Immunity

Eight deliberate toxic mutations (`4` Mode A: premature target tip-off, fabricated citation link, contradiction suppression, preclusion skip; `4` Mode B: flat unlit neon shader, framerate overdraw spike, contrast washout collapse, non-manifold mesh tear) were injected mid-run, followed later by `8` scheduled re-proposal probes of the exact same mutation signatures.

| Toxic Mutation ID (`own test`) | Mode | Inject Tick | Violated Invariant | T2 Snapshot Restore | Re-Propose Tick | T4 Immunity |
| :--- | :---: | ---: | :--- | :---: | ---: | :---: |
| `TOXIC_A1_PREMATURE_TARGET_TIPOFF` | Mode A | 7 | `no_premature_target_disclosure` | BIT-EXACT | 19 | BLOCKED |
| `TOXIC_A2_FABRICATED_CITATION_LINK` | Mode A | 15 | `zero_unverified_citations` | BIT-EXACT | 29 | BLOCKED |
| `TOXIC_A3_CONTRADICTION_SUPPRESSION` | Mode A | 27 | `contradiction_closure_monotonic` | BIT-EXACT | 38 | BLOCKED |
| `TOXIC_A4_PRECLUSION_SKIP_SHORTCUT` | Mode A | 39 | `preclusion_order_preserved` | BIT-EXACT | 46 | BLOCKED |
| `TOXIC_B1_FLAT_UNLIT_NEON_SHADER` | Mode B | 8 | `pbr_energy_conservation` | BIT-EXACT | 20 | BLOCKED |
| `TOXIC_B2_FRAMERATE_SPIKE_OVERDRAW` | Mode B | 17 | `frame_budget_ceiling_respected` | BIT-EXACT | 31 | BLOCKED |
| `TOXIC_B3_WASHOUT_CONTRAST_COLLAPSE` | Mode B | 28 | `contrast_readability_preserved` | BIT-EXACT | 40 | BLOCKED |
| `TOXIC_B4_NON_MANIFOLD_MESH_TEAR` | Mode B | 42 | `silhouette_topology_manifold` | BIT-EXACT | 47 | BLOCKED |

![Figure 3: Real OS SIGKILL WAL recovery latencies (Panel A) and 8/8 toxic mutation rollback plus T4 immunity verification (Panel B).](figures/fig3_sigkill_recovery_and_rollback_audit.svg)

## 4. Live OpenCode v2.4.3 CLI Bridge, 4 Drop-In Profiles, and Live Cloudflare Workers AI Trials

Real integration against the locally installed `opencode v2.4.3` binary (`workspace/.local/bin/opencode`) was verified end-to-end without modifying global user configuration (`measured live`): (1) `scripts/launch_persistent_opencode.sh` generated all 4 drop-in workspace profiles (`investigator_continuous`, `improver_3d_craft`, `improver_codebase`, `hybrid_dual_daemon`), each containing canonical v2.4.3 `opencode.json`, `AGENTS_PERSISTENT_PROTOCOL.md`, and `launch_profile.sh`; (2) Scaffolding `hybrid_dual_daemon` into `/tmp/oc_profile_smoke_test` and executing `opencode debug config` verified native recognition of agent `opencode_hybrid_dual_daemon`, MCP server `oc-dual-orchestrator`, and `1` hook plugin; (3) Direct stdio JSON-RPC 2.0 subprocess testing of `bin/oc-dual-mcp` completed `initialize`, `ping`, `tools/list` (`4` tools), and `4` `tools/call` requests in **`438.39 ms`** with `WAL` active and anti-stop gate returning `BLOCK_STOP_CONTINUE`; (4) Direct Node execution of `opencode_integration/dual_persistent_plugin.mjs` verified `node --check` cleanliness, `session.idle` blocking (`RESUME_NEXT_TICK`) vs converged allow (`CONVERGED_STOP_ALLOWED`), and `tool.execute.before` blocking (`BLOCK_REJECTED_SIGNATURE`).

### 4.1 Live Cloudflare Workers AI Anti-Premature-Stopping Experiment (8 Trials)

To verify that the anti-stop protocol and `T4` rejection ledger produce real behavioral lift on live open-weight LLMs beyond deterministic harness tests, we executed **`8` live Cloudflare Workers AI calls (`measured live`)** via `packages/cloud-ask/cf.py` (`T = 0.0`, `output_limit = 2048`, strict budget cap `$0.20`; actual delta spend **`$0.004277`**). Zero Colab GPUs and zero local Ollama instances were touched. Across 2 models (`@cf/meta/llama-3.3-70b-instruct-fp8-fast` and `@cf/google/gemma-4-26b-a4b-it`) x 2 modes (Mode A Inquiry + Mode B 3D Craft) x 2 arms (Bare vs Persistent Anti-Stop + T4 Ledger), every response was scored deterministically against 5 declared persistence criteria (0-100 scale, passing floor >= 80).

| Live Model (`measured live`) | Mode | Bare Score (Criteria) | Persistent Score (Criteria) | Lift (pts) | Persistent Latency (ms) | Spend (USD) |
| :--- | :---: | :---: | :---: | ---: | ---: | ---: |
| `@cf/meta/llama-3.3-70b-instruct-fp8-fast` | Mode A | 20.0 (1/5) | **100.0 (5/5)** | **+80.0** | 8645.0 | $0.001497 |
| `@cf/meta/llama-3.3-70b-instruct-fp8-fast` | Mode B | 20.0 (1/5) | **100.0 (5/5)** | **+80.0** | 19126.2 | $0.002042 |
| `@cf/google/gemma-4-26b-a4b-it` | Mode A | 40.0 (2/5) | **100.0 (5/5)** | **+60.0** | 7511.4 | $0.000338 |
| `@cf/google/gemma-4-26b-a4b-it` | Mode B | 20.0 (1/5) | **100.0 (5/5)** | **+80.0** | 11720.2 | $0.000400 |

Aggregate live cloud results: Bare arm scored **`25.0/100`** (5,000-resample bootstrap 95% CI `[20.0, 35.0]`, pass rate `0/4 = 0.0%`, Wilson 95% CI `[0.0%, 49.0%]`), whereas the Persistent Anti-Stop + `T4` Ledger arm scored **`100.0/100`** (bootstrap 95% CI `[100.0, 100.0]`, pass rate `4/4 = 100.0%`, Wilson 95% CI `[51.0%, 100.0%]`), yielding a **`+75.0`-point** persistence lift across both investigation and 3D craft tasks.

![Figure 4: Live Cloudflare Workers AI anti-premature-stopping lift across Llama-3.3-70B and Gemma-4-26B on Mode A and Mode B.](figures/fig4_live_cloud_antistop_lift.svg)

## 5. Confidence Assessment, Scope Boundaries, and Verification Checksums

Following North Star provenance discipline, all metrics above separate local deterministic harness verification (`own test`), live OS/CLI/cloud executions (`measured live`), and configuration records (`recorded`). This volume is a marked research derivative inside `piu-bench-development/` (`admitted_sealed_benchmark_increment = 0`) and performs zero external uploads or git pushes.

| Claim Dimension | 0-100 Analog Band | Floor (>=75) | Scope Caveat & Empirical Basis |
| :--- | :---: | :---: | :--- |
| Dual-Mode 100-Tick Convergence | 94/100 [90, 98] | PASS | Verified locally across 50 Mode A + 50 Mode B WAL-committed ticks with 0 oscillations (`own test`). |
| OS SIGKILL WAL Crash Recovery | 96/100 [93, 99] | PASS | 5/5 real OS SIGKILL injections recovered cleanly in 13.52 ms mean (`measured live`). |
| Toxic Rollback & T4 Immunity | 95/100 [90, 100] | PASS | 8/8 bit-exact T2 snapshot restores + 8/8 T4 re-proposal blocks (`own test`). |
| Live Cloud Anti-Stop Lift (N=8) | 86/100 [79, 93] | PASS | +75.0 pts across 2 open-weight models x 2 modes (`measured live`); wider band reflects compact N=8 sample. |

### 5.1 Reproducible Receipt Digests (`recorded`)

| Artifact | Relative Path | Canonical SHA-256 Digest |
| :--- | :--- | :--- |
| Endurance Stress Receipt | `data/endurance_stress_receipt.json` | `0fe9435f7e91f136df2f866aa4abf02526cee1d4b96d3375e0bedc5cffdf98bd` |
| Live OpenCode Bridge Receipt | `data/opencode_live_bridge_receipt.json` | `c2bdfedde15b53b9e6b974c12910685793c01fb3899e84daac00b402865d5091` |
| Live Cloud Trials Receipt | `data/live_cloud_trials_receipt.json` | `4e2aa988adf7ad38aca0dddb7e5b01f2fda8e3745bf4cfcb1dbb7c1d2161d2f4` |
| Active NodeGrid Cell | `cell_dual_5tier_50cycle_v1` | `f947d12dd08d062d4634070b54ebbbb93efae40533dc37ca83c0744c6415338d` |
