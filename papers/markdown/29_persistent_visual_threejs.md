# Persistent Multi-Generation Visual Design Evolution and Interactive 3D WebGL2 / Three.js Epistemic Investigation Graphs

**Volume 29 Technical Research Paper | Persistent Visual Genome, 10D Quantitative Critic Loop & Offline 3D Architecture**
**Date:** 2026-12-26 | **Provenance:** Marked Synthetic Research Derivative (`admitted_sealed_benchmark_increment = 0`, `sme_verified = false`, `$0.00` cloud LLM spend)

> **Abstract.** Generative visual interfaces, interactive WebGL / Three.js scenes, and analytical cockpits routinely suffer from "one-shot AI visual slop": uncalibrated neon palettes, flat unlit geometry floating in empty space, occluded labels, weak WCAG contrast, and session-to-session regression whenever a new build starts from scratch. This paper specifies and empirically validates a seven-strategy **Persistent Visual-Evolution Architecture** backed by a SQLite WAL Taste & Rejection Ledger (`visual_genome.sqlite3`), a MAP-Elites quality-diversity archive, a fail-closed `GridLedger` procedural shader and lighting rig library, a deterministic headless Playwright virtual-clock capture harness (`offline=True`), and a 10-dimension analog quantitative visual critic (`0 to 100` `[lo, hi]` with bootstrap and Wilson 95% confidence intervals). Executed live across three full generations (`Gen 1 Raw Baseline` -> `Gen 2 Studio Rim-Lit & Strata` -> `Gen 3 Editorial Architectural Polish`) on a 100% offline WebGL2 / Three.js-compatible 3D Epistemic Investigation Graph Cockpit (`EG-01`, `EG-02`, `EG-03`), the loop achieves a verified monotonic composite lift from **53.27 [40.82, 66.26]** (Gen 1) to **81.06 [64.56, 94.01]** (Gen 2, paired gain +27.79) and **94.47 [89.68, 98.42]** (Gen 3, total gain **+41.20 points**, Wilson invariant pass rate **100.0% [72.25, 100.00]**), while resolving **9 of 9** logged visual defects and rendering interactively at **4.20 ms/frame** with zero external network calls.

## 1. Problem Diagnosis: Why One-Shot Generative Visuals Regress

Standard AI coding workflows treat visual design, 3D WebGL scenes, and analytical dashboards as stateless text generation. Even when an engineer corrects flat shading, cropped framing, or unreadable labels inside one conversation, those corrections evaporate the moment the next project opens. Five structural failure modes recur across one-shot 3D and UI builds:

1. **Absence of Persistent Negative Memory:** Rejected visual anti-patterns (oversaturated neon borders, pitch-black voids without ground references, colliding 2D callouts over 3D meshes) are never recorded in a durable queryable store, allowing identical regressions to reappear in subsequent generations.
2. **Unverified Visual Aesthetics:** Without automated headless pixel and DOM measurement, visual quality claims rest on subjective prose rather than measurable WCAG contrast ratios, HSV neon-saturation fractions, silhouette occupancy, and bounding-box collision counts.
3. **Nondeterministic Animation Drift:** Real-time `requestAnimationFrame` clocks produce non-reproducible screenshots across runs, preventing bit-stable perceptual diffing and automated visual regression gates.
4. **External CDN Fragility:** Relying on remote script CDNs for Three.js or fonts causes silent blank canvases under offline, air-gapped, or CSP-restricted environments.
5. **Hardcoded Magic Constants:** Embedding lighting gains, camera distances, tessellation segments, and spacing directly in ad-hoc scripts prevents systematic grid search, Pareto ranking, or automatic boundary expansion.

## 2. Seven Persistent Strategies for Compounding Visual & Three.js Quality

To convert visual craft from ephemeral prompt luck into a permanently compounding engineering asset, we establish seven interlocking persistent strategies implemented directly inside `persistent-visual-threejs-lab-v1/`:

![Figure 1: Closed-loop persistent visual evolution architecture connecting NodeGrid genomes, offline WebGL2/Three.js rendering, headless virtual-clock capture, 10D critic evaluation, SQLite WAL persistence, MAP-Elites archiving, and warm-start retrieval.](figures/fig1_evolution_architecture.svg)

| # | Persistent Strategy | Durable Substrate | Quantitative Gate / Mechanism | Failure Mode Permanently Eliminated |
| :--- | :--- | :--- | :--- | :--- |
| **S1** | **SQLite WAL Taste & Rejection Ledger** | `data/visual_genome.sqlite3` (`rejection_ledger`) | Logs every dimension below threshold with SHA-256 receipt and permanent negative-constraint rule | Eliminates cross-session regression to prior AI visual slop |
| **S2** | **MAP-Elites Quality-Diversity Archive** | `map_elites_archive` table (`luminance x density`) | Niche replacement only on strict `ci_low` or composite dominance; tracks Pareto frontier vs. `ms/frame` | Prevents collapse to one homogenous style while preserving top quality per aesthetic niche |
| **S3** | **10D Analog Visual Critic (`[lo, hi]`)** | `src/visual_critic_evaluator.py` | Measures real PNG pixels (WCAG, Sobel PBR gradient, HSV neon fraction, occupancy) + Playwright DOM IoU | Replaces subjective taste guesses with reproducible `$0.00` numerical telemetry |
| **S4** | **`GridLedger` Procedural PBR & Rig Library** | `shader_rig_library` table + `NodeGrid` | Sequential 7-stage promotion (`represented` -> `promoted`) + Boundary Auto-Expansion on saturated axes | Blocks unverified shaders, flat lighting rigs, or broken camera presets from shipping |
| **S5** | **Virtual-Clock Headless Capture Guard** | `window.__STUDIO_API__.setVirtualTime` | Bit-exact `0.00%` duplicate frame diff under Playwright `offline=True`, `0` console/network errors | Eliminates flaky visual snapshots and guarantees air-gapped 3D reliability |
| **S6** | **Single-Source Declarative Design Grid** | `config/visual_evolution_grid.json` | Drives WebGL2 uniforms, HUD CSS tokens, critic bounds, and paper layout; AST-gated zero magic literals | Eliminates parameter drift between shader code, UI chrome, and evaluation thresholds |
| **S7** | **Contrastive Delta & Warm-Start Retrieval** | `evolution_deltas` + `query_warm_start_brief()` | Stores exact `(Gen k -> Gen k+1)` mutated axes + paired bootstrap 95% CI gains for next-run seeding | Guarantees every future 3D/UI build warm-starts at the promoted Pareto champion |

## 3. Persistent Visual Genome Schema, MAP-Elites Archive & `GridLedger` Promotion

The SQLite WAL database (`data/visual_genome.sqlite3`, journal mode `wal`, SHA-256 `19720deb1a3b9ce2750b...`) persists six relational tables: `visual_generations` (3 rows), `critic_dimension_scores` (30 rows), `rejection_ledger` (9 logged, 9 resolved), `map_elites_archive` (2 active niches), `shader_rig_library` (6/7 promoted), and `evolution_deltas` (2 contrastive transitions).

### 3.1 MAP-Elites Niche Champions & Pareto Frontier

Candidates are partitioned across behavioral niches (`luminance_niche :: density_niche`). Promoting a candidate requires strict statistical improvement on the lower confidence bound (`ci_low`) or higher composite score at equal lower bound:

| MAP-Elites Niche Key | Champion Generation | Composite Score | Lower 95% CI (`ci_low`) | Render Latency |
| :--- | :--- | ---: | ---: | ---: |
| `architectural_slate::analytical_cockpit` | `gen3_editorial_promoted` | 94.47 | 89.68 | 4.20 ms |
| `dark_studio::dense_telemetry` | `gen1_raw_baseline` | 53.27 | 40.82 | 2.48 ms |

In addition, `compute_pareto_frontier()` tracks non-dominance across `(maximize composite_score, minimize avg_frame_ms)`. Across quality and statistical certainty (`composite_score`, `ci_low`, and Wilson hard-invariant pass rate), Gen 3 strictly dominates both Gen 1 and Gen 2 (`94.47` vs. `81.06` and `53.27`), while all three generations remain well inside the `16.7 ms` 60 FPS real-time budget (`2.48 ms`, `3.09 ms`, `4.20 ms` under SwiftShader CPU rasterization), placing Gen 3 at the peak-quality Pareto corner.

### 3.2 `GridLedger` Reusable Shader, Lighting & Camera Asset Library

Every procedural GLSL shader, 3-point lighting rig, geometry builder, and camera preset passes fail-closed sequential transitions (`represented` -> `applicable` -> `proposed` -> `dispatched` -> `evaluated` -> `verified` -> `promoted`). Uncalibrated Gen-1 baseline shaders remain halted at `evaluated` and are barred from warm-start seeding:

| Asset ID | Asset Kind | Reusable Visual Primitive Description | `GridLedger` Stage |
| :--- | :--- | :--- | :--- |
| `CAM-PRESET-QUARTET-V3` | `camera_rig` | Damped Spherical Orbit Controller + 4 Calibrated Architectural Presets | `promoted` |
| `GEOM-STRATA-DISC-SPINE-V3` | `procedural_geometry` | Translucent Temporal Strata Discs + Blueprint Ground Grid + Vertical Spine | `promoted` |
| `RIG-STUDIO-3PT-OBSIDIAN-V3` | `lighting_rig` | Calibrated Architectural 3-Point Studio Rig (Warm Key, Steel Fill, Ice Rim) | `promoted` |
| `SHADER-BARRIER-CONTAINMENT-V3` | `fragment_shader` | Animated Crimson Containment Plane Shader for Cannot-Link & Action Locks | `promoted` |
| `SHADER-PBR-GGX-RIM-V3` | `fragment_shader` | Cook-Torrance Microfacet PBR + Fresnel Rim + Exponential Depth Fog | `promoted` |
| `SHADER-SHOCKWAVE-PROPAGATION-V3` | `fragment_shader` | Expanding Counterfactual Fresnel Shockwave Shell & Equatorial Torus | `promoted` |
| `SHADER-RAW-FLAT-V1` | `fragment_shader` | Uncalibrated Single-Light Flat Baseline Shader (Archived Rejection Reference) | `evaluated` |

**Boundary Auto-Expansion Proof (Rule 01):** When empirical optimization saturates the upper bound of `rim_light_intensity_pct` (`100` in Grid Generation `1`), `NodeGrid.auto_expand_axis()` deterministically emits Grid Generation `2` expanding the axis ceiling to `120` without editing operational Python code.

## 4. 10-Dimension Quantitative Visual Critic Methodology

Each generation is rendered offline inside headless Playwright Chromium (`1440 x 860`, WebGL2 SwiftShader ANGLE, `offline=True` with active external-URL route abort). The critic computes ten orthogonal dimensions on the `0 to 100` analog scale with explicit `[lo, hi]` uncertainty bounds:

- **D1 Luminance & WCAG Contrast:** Evaluates exact WCAG 2.1 relative luminance contrast ratios across live DOM foreground/background pairs alongside PNG `p90 - p10` tonal range.
- **D2 3D PBR Depth & Rim Modeling:** Measures Sobel gradient 90th percentile strictly across active foreground 3D geometry pixels, highlight tail (`p95 - median`), and 3-point PBR / Fresnel / fog rig presence.
- **D3 Camera Framing & Silhouette:** Applies row-wise baseline subtraction (`p10` per scanline, invariant to vertical studio sky gradients) to measure true foreground occupancy around the `0.34` sweet spot, penalizing clipped projected nodes and uniform flat sizing.
- **D4 Spatial Breathing & Whitespace:** Quantifies unobstructed central viewport fraction (`1 - hud_coverage_fraction`) and architectural chrome discipline.
- **D5 Typographic Hierarchy & Legibility:** Audits live computed title-to-body ratio (`>= 1.45x`), minimum rendered font size (`>= 11 px`), `font-variant-numeric: tabular-nums`, and zero clipped text boxes.
- **D6 Palette Restraint & Anti-Neon:** Converts captured PNG pixels to HSV, directly penalizing oversaturated neon pixels (`S > 0.84` and `V > 0.72`) and chaotic chromatic hue entropy.
- **D7 Ground Grid & Strata Clarity:** Combines vertical structural edge energy with explicit verification of floor blueprint grid, translucent `T0-T3` strata discs, vertical timeline spine, node drop-stems, and barrier planes.
- **D8 HUD & Label Non-Occlusion:** Computes exact pairwise bounding-box intersection counts across all projected 2D node callouts and verifies zero overlap between 3D node centers and HUD panels.
- **D9 Offline & Anti-Slop Runtime Integrity:** Audits 10 binary hard invariants (0 console errors, 0 page errors, 0 external network requests, active WebGL2, 0 Unicode dashes, bit-stable virtual clock, 3D edge tubes, barrier geometry, Three.js export schema, WCAG AA minimum) with exact Wilson 95% CI.
- **D10 Interactive Frame Budget & Shockwave Delta:** Measures SwiftShader `ms/frame` over 12 deterministic steps, verifies top-down orbit pixel delta, and proves live interactive counterfactual node flip via both pixel difference (`hero` vs. `shockwave` PNG) and computed proof-score shift.

## 5. Live Experimental Proof: Three-Generation 3D Visual Evolution

We executed the full persistent evolution loop live across three compiled offline HTML artifacts (`gen1_baseline.html`, `gen2_studio.html`, and `THREEJS_EPISTEMIC_GRAPH_STUDIO.html`) visualizing three synthetic H6 epistemic graphs (`EG-01` Silent Payee Flip, `EG-02` Coerced Recantation, `EG-03` Exonerating Lawful Loan) across four vertical time strata (`T0 Intake` -> `T1 Discovery` -> `T2 Corroboration` -> `T3 Action Gate`).

@@PLATE|Plate 1: Real headless Playwright Chromium WebGL2 captures (1440x860, offline=True) proving visual progression across all three generations on EG-01.|captures/gen1_hero.png::(a) Gen 1 Raw Baseline (Composite 53.27, Rejected)|captures/gen2_hero.png::(b) Gen 2 Studio Rim-Lit & Strata (Composite 81.06)|captures/gen3_hero.png::(c) Gen 3 Editorial Architectural Polish (Composite 94.47, Promoted)@@

### 5.1 Quantitative 10-Dimension Scorecard & Paired Bootstrap 95% CIs

| Dimension (0 to 100) | Gen 1 `[lo, hi]` | Gen 2 `[lo, hi]` | Gen 3 `[lo, hi]` | Lift (G1 -> G3) |
| :--- | ---: | ---: | ---: | ---: |
| Luminance & WCAG Contrast | 34.80 [32.4, 37.2] | 76.35 [74.0, 78.8] | **79.74** [77.3, 82.1] | +44.94 |
| 3D PBR Depth & Rim Modeling | 40.29 [37.9, 42.7] | 57.10 [54.7, 59.5] | **95.75** [93.3, 98.2] | +55.46 |
| Camera Framing & Silhouette | 74.34 [71.9, 76.7] | 96.62 [94.2, 99.0] | **97.40** [95.0, 99.8] | +23.06 |
| Spatial Breathing & Whitespace | 62.14 [59.7, 64.5] | 83.08 [80.7, 85.5] | **83.28** [80.9, 85.7] | +21.14 |
| Typographic Hierarchy & Legibility | 73.18 [70.8, 75.6] | 98.79 [96.4, 100.0] | **100.00** [97.6, 100.0] | +26.82 |
| Palette Restraint & Anti-Neon | 32.46 [30.1, 34.9] | 100.00 [97.6, 100.0] | **100.00** [97.6, 100.0] | +67.54 |
| Ground Grid & Strata Clarity | 12.50 [10.1, 14.9] | 18.69 [16.3, 21.1] | **88.50** [86.1, 90.9] | +76.00 |
| HUD & Label Non-Occlusion | 88.00 [85.6, 90.4] | 100.00 [97.6, 100.0] | **100.00** [97.6, 100.0] | +12.00 |
| Offline & Anti-Slop Integrity | 60.00 [57.6, 62.4] | 80.00 [77.6, 82.4] | **100.00** [97.6, 100.0] | +40.00 |
| Frame Budget & Shockwave Delta | 55.00 [52.6, 57.4] | 100.00 [97.6, 100.0] | **100.00** [97.6, 100.0] | +45.00 |
| **Composite Mean (95% Boot CI)** | **53.27 [40.82, 66.26]** | **81.06 [64.56, 94.01]** | **94.47 [89.68, 98.42]** | **+41.20** |
| **Hard Invariants (95% Wilson CI)** | 60.0% [31.27, 83.18] | 80.0% [49.02, 94.33] | **100.0% [72.25, 100.00]** | **+40.0 pp** |
| **Min WCAG / Neon Pixels (%)** | 2.93:1 / 2.89% | 6.92:1 / 0.00% | **8.96:1 / 0.00%** | **+6.03 / -2.89pp** |
| **Render Latency / Collisions** | 2.48 ms / 1 | 3.09 ms / 0 | **4.20 ms / 0** | **0 collisions** |

Paired bootstrap 95% confidence intervals confirm statistically decisive monotonic improvements at both transitions: **Gen 1 -> Gen 2** achieved **+27.79 points** (95% CI `[17.66, 40.06]`, `17` mutated genome axes), and **Gen 2 -> Gen 3** achieved an additional **+13.40 points** (95% CI `[1.38, 28.19]`, `15` mutated axes, strict quality-certainty dominance over Gen 2).

![Figure 2: Measured 10-dimension visual quality progression comparing Gen 1 Raw Baseline, Gen 2 Studio Rim-Lit, and Gen 3 Editorial Architectural Polish with exact [lo, hi] whiskers.](figures/fig2_ten_dim_progression.svg)

### 5.2 Persistent Rejection Ledger & Closed-Loop Defect Resolution

Every failing dimension below threshold generated a permanent negative constraint in `rejection_ledger`. All **9** logged rejections across Gen 1 and Gen 2 were verified resolved (**9/9 = 100.0%**) by Gen 3:

| Source Generation | Failure Signature Code | Severity | Score | Resolved In | Permanent Negative Constraint Rule |
| :--- | :--- | :--- | ---: | :--- | :--- |
| `gen1_raw_baseline` | `MISSING_GROUND_STRATA_ANCHOR` | high | 12.50 | `gen3_editorial_promoted` | Never float 3D graph nodes in empty void; render blueprint ground grid, T0-T3 translucent strata discs, spine, and drop stems. |
| `gen1_raw_baseline` | `NEON_SATURATION_SLOP` | high | 32.46 | `gen2_studio_lit` | Ban oversaturated neon RGB borders/lines; restrict palette to obsidian-slate canvas plus calibrated semantic hues. |
| `gen1_raw_baseline` | `WCAG_CONTRAST_DEFICIT` | high | 34.80 | `gen2_studio_lit` | Enforce >= 7:1 primary HUD foreground/background contrast and calibrated dynamic luminance spread. |
| `gen1_raw_baseline` | `FLAT_UNLIT_PRIMITIVE` | high | 40.29 | `gen3_editorial_promoted` | Ban single-light flat shading; require 3-point PBR studio rig, Fresnel rim highlight, and exponential depth fog. |
| `gen1_raw_baseline` | `STATIC_OR_SLUGGISH_INTERACTION` | medium | 55.00 | `gen2_studio_lit` | Require smooth damped orbit camera presets and interactive counterfactual node flip with visible 3D shockwave propagation. |
| `gen1_raw_baseline` | `RUNTIME_OR_OFFLINE_INVARIANT_FAIL` | medium | 60.00 | `gen2_studio_lit` | Enforce zero console/page errors, zero external network calls, 3D edge tubes, barrier planes, and Three.js export schema. |
| `gen1_raw_baseline` | `HUD_VIEWPORT_CLUTTER` | medium | 62.14 | `gen2_studio_lit` | Ban floating overlapping cards; dock slim architectural side rails leaving > 56% unobstructed central viewport. |
| `gen2_studio_lit` | `MISSING_GROUND_STRATA_ANCHOR` | high | 18.69 | `gen3_editorial_promoted` | Never float 3D graph nodes in empty void; render blueprint ground grid, T0-T3 translucent strata discs, spine, and drop stems. |
| `gen2_studio_lit` | `FLAT_UNLIT_PRIMITIVE` | medium | 57.10 | `gen3_editorial_promoted` | Ban single-light flat shading; require 3-point PBR studio rig, Fresnel rim highlight, and exponential depth fog. |

## 6. Interactive 3D Counterfactual Propagation & Multi-Scenario Generalization

Beyond static aesthetics, `THREEJS_EPISTEMIC_GRAPH_STUDIO.html` delivers a self-contained interactive WebGL2 3D PBR + GLSL 300 es engine structured with Three.js-compatible primitives (`PerspectiveCamera3D`, `OrbitController3D`, `Raycaster3D`, procedural sphere/octa-prism/torus/Bezier-tube/strata-disc/barrier builders, and `exportThreeJsSceneJson()` targeting Three.js `0.187.0`).

@@PLATE|Plate 2: Gen 3 multi-angle architectural verification and live interactive counterfactual flip (EG01-N3).|captures/gen3_top.png::(a) Gen 3 Top Plan Preset: Concentric T0-T3 Strata & Crimson ACTION LOCK Barrier|captures/gen3_shockwave.png::(b) Gen 3 Live Counterfactual Flip (EG01-N3): 3D Fresnel Shockwave & Proof Shift 78.7% -> 53% (-25.7pp)@@

Clicking any 3D node (or triggering via the right Inspector) executes exact ray-proximity hit testing, flips that node's epistemic polarity, recalculates downstream proof confidence `[lo, hi]` and action-gate status, ripples all incident curved edge tubes into active amber flow, and launches an expanding translucent **3D Fresnel Shockwave Sphere + Equatorial Torus Ring** outward across the vertical strata. On `EG-01`, flipping `EG01-N3` shifts overall proof from **78.7%** to **53%** (**-25.7 pp**, `4` rippled edges, real captured pixel diff **5.17%**).

@@PLATE|Plate 3: Domain-agnostic 3D engine generalization across contrasting H6 epistemic topologies under identical promoted Gen 3 genome tokens.|captures/gen3_eg02_hero.png::(a) EG-02 Coerced Recantation: Documentary Wedge Holds (81.9% Proof) + Crimson Safeguarding Lock|captures/gen3_eg03_hero.png::(b) EG-03 Exonerating Lawful Loan: Dual Crimson CANNOT_LINK + ACTION LOCK Retracts Suspicion to 35.0%@@

## 7. Limitations, Epistemic Boundaries & Cryptographic Artifact Ledger

1. **Synthetic Research Derivatives:** All three H6 graphs (`EG-01`, `EG-02`, `EG-03`) are marked synthetic research derivatives (`sme_verified = false`, `admitted_sealed_benchmark_increment = 0`); visual telemetry measures rendering and interaction quality rather than legal adjudication accuracy.
2. **Software WebGL2 Rasterization:** Headless capture latency (`4.20 ms/frame`) was measured on Chromium SwiftShader ANGLE CPU rasterization; discrete hardware GPUs run substantially faster, while ultra-high-DPI mobile browsers should continue to enforce `devicePixelRatio <= 2`.
3. **Rule 01, Rule 02 & NS-11 Verification:** Every operational Python file in `src/` passes `ZeroHardcodedValuesAstGate` (`0` violations), `DomainAgnosticNamingGate` (`0` violations), `UnicodeDashHygieneGate` (`0` em/en dashes), `node --check` JS validation (`0` errors), and offline Playwright capture (`0` external requests, `0` console errors, `0.00%` virtual-clock replay drift).

| Artifact Path (Relative to Lab Root) | Role | SHA-256 Receipt (First 20 Hex) |
| :--- | :--- | :--- |
| `config/visual_evolution_grid.json` | Rule 01 NodeGrid specification | `542b7ffb7d1c8fdbe258` |
| `data/visual_genome.sqlite3` | SQLite WAL Taste, MAP-Elites & GridLedger DB | `19720deb1a3b9ce2750b` |
| `gen1_baseline.html` | Archived Gen 1 Raw Baseline HTML | `34ad85ac99529db3bca5` |
| `gen2_studio.html` | Archived Gen 2 Studio Rim-Lit HTML | `d18b67095e2383879810` |
| `THREEJS_EPISTEMIC_GRAPH_STUDIO.html` | Promoted Gen 3 Offline 3D Cockpit HTML | `d385e7111b5e4cc342d1` |
| `captures/gen1_hero.png` | Real Playwright Gen 1 Hero Capture | `7d660e935323abbd6115` |
| `captures/gen2_hero.png` | Real Playwright Gen 2 Hero Capture | `d4ef2d970f14621b1d0e` |
| `captures/gen3_hero.png` | Real Playwright Gen 3 Hero Capture | `398a29fe1b84a630b875` |
| `captures/gen3_top.png` | Real Playwright Gen 3 Top Plan Capture | `0e7b1d46807a317ebea0` |
| `captures/gen3_shockwave.png` | Real Playwright Gen 3 Shockwave Flip Capture | `95f66e19a5531688d8cf` |

### 7.1 Deterministic Reproduction & Warm-Start Consumption

Any downstream agent or Three.js engineering workflow can reproduce the full three-generation visual evolution pipeline, re-verify all seven conformance and PDF QA tests, or query the promoted Pareto champion and learned negative constraints directly from `data/visual_genome.sqlite3`:

1. **Re-run 3-Generation Playwright Evolution & SQLite Ledger:** `PYTHONPATH=. python3 -m src.evolution_runner`
2. **Re-compile Formal Lean Booktabs Volume 29 PDF & PyMuPDF QA:** `PYTHONPATH=. python3 -m src.paper_pdf_compiler`
3. **Run Full Conformance, AST, Naming, SQLite & PDF Test Suite:** `PYTHONPATH=. pytest -v`
4. **Warm-Start Retrieval for New 3D/UI Projects:** Call `VisualGenomeStore(db_path, grid).query_warm_start_brief("architectural_slate", "analytical_cockpit")` to inherit the promoted Gen 3 genome, all six promoted `GridLedger` shader/rig assets, and all nine active negative constraints before generating frame one.
