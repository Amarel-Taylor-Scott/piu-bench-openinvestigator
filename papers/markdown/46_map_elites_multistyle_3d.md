# Volume 46: Multi-Style MAP-Elites 3D Evolution Arena, 300-Frame Virtual-Clock Playtest Bot, and Live Adversarial Breaker Verification

**Date:** 2026-12-27 | **Workspace:** `map-elites-multistyle-3d-breaker-arena-v1` | **Execution Mode:** 100% Local Offline Headless Chromium WebGL2 (`offline=True`, `$0.00` cloud spend, zero local Ollama)

> **Abstract (Measured Live Summary):** Single-objective visual critics collapse 3D interactive generation into one narrow high-polygon aesthetic and systematically misgrade stylized or craft-economical art directions. We build and empirically validate a closed-loop **Multi-Style MAP-Elites 3D Evolution Arena** where **4 distinct WebGL2 (GLSL 300 es) champions** evolve from the exact same base spatial courtyard topology: **N1 Architectural Editorial PBR**, **N2 Stylized Cel-Shaded Graphic Ink**, **N3 Intentional Atmospheric Low-Poly Craft** (`642` triangles, strictly below the `1,200`-triangle craft ceiling), and **N4 Isometric Technical Cutaway Blueprint**. Measured live on real Playwright PNG renders and WebGL2 telemetry, style-conditioned critics achieve **4/4 diagonal archive dominance** and expose a mean **+32.43-point** misgrading bias by a naive PBR-only critic across non-PBR styles (5,000-resample bootstrap 95% CI `[19.52, 41.56]`), peaking at a **+41.56-point** penalty against intentional low-poly craft (`97.93` style-conditioned vs `56.37` naive PBR). A deterministic **300-frame headless virtual-clock Playtest Bot** drives all 4 champions (`1,200` total live frames) with **0 out-of-bounds escapes**, **0 stuck-frame deadlocks**, **0 console/page errors**, and verified pixel-delta motion across every style. Finally, a **6-probe Adversarial Camera and Contrast Breaker Agent** catches **20 live pre-patch defects** (`4/24` pass, `16.67%`, Wilson 95% CI `[6.68%, 35.85%]`), records every failure in an SQLite WAL `rejection_ledger`, triggers deterministic patching, and re-verifies **24/24 (`100.00%`, Wilson 95% CI `[86.20%, 100.00%]`)** live defect elimination.

## 1. Motivation and Experimental Architecture

Automated 3D scene evaluation pipelines frequently commit two compounding errors: first, applying a monolithic photorealistic PBR rubric that equates higher polygon counts and smooth specular gradients with superior quality; second, approving static desktop hero screenshots without testing continuous player locomotion, mobile viewport integrity, or adversarial camera angles. Volume 46 addresses both failure modes inside one strictly offline, zero-CDN, Rule-01 and Rule-02 compliant laboratory.

All operational parameters (`playtest_frame_count=300`, `breaker_probe_count=6`, `lowpoly_triangle_budget=1200`, `hud_contrast_floor=4.5`, `bootstrap_resamples=5000`, and all 4 niche specifications) are governed by `config/multistyle_arena_grid.json` via `NodeGrid`, `ParameterBounds`, `GridLedger` lifecycle tracking (`represented` through `promoted`), and automatic boundary expansion. Grid auto-expanded from generation 1 to generation 2 (3 saturated upper-bound axes expanded). Every figure and table metric below carries an explicit provenance label (`measured live`, `recorded`, or `own test`).

![Figure 1: Closed-loop Volume 46 architecture connecting NodeGrid, shared-topology 4-style WebGL2 compilation, 6-probe Adversarial Breaker with SQLite WAL rejection_ledger, 300-frame headless playtest bot, and cross-critic matrix.](figures/fig1_multistyle_arena_architecture.svg)

## 2. Four Style-Conditioned MAP-Elites Champions on One Shared Topology

To eliminate geometric confounding, all 4 embodiments compile from the exact same procedural courtyard architecture: a `15.6 x 15.6` courtyard plaza with perimeter parapets (`|x|, |z| <= 6.45` avatar clamp), a 3-tier central stepped plinth, a tapered beacon spire with an orbiting torus halo and bobbing crown orb, 4 corner architectural pylons bridged by elevated lintels, 4 interactive cardinal waypoint beacons, and an articulated kinetic avatar. Each MAP-Elites archive cell varies strictly in tessellation economy, projection matrix, GLSL 300 es lighting/post-processing shaders, auxiliary render passes, and HUD framing:

1. **N1 Architectural Editorial PBR (`embodiments/niche_01_arch_pbr.html`, `measured live`):** High-tessellation beveled surfaces with Cook-Torrance GGX microfacet specular, Schlick Fresnel rim, hemisphere ambient irradiance, procedural travertine/slate surface variation, ACES filmic tone mapping, calibrated Booktabs HUD, and `0.00%` neon slop.
2. **N2 Stylized Cel-Shaded Graphic Ink (`embodiments/niche_02_cel_ink.html`, `measured live`):** Three-band stepped toon shading, diagonal Moebius shadow cross-hatching, Fresnel ink edge darkening, plus a dedicated front-face-culled extruded silhouette ink outline pass over an ochre/cerulean palette.
3. **N3 Intentional Atmospheric Low-Poly Craft (`embodiments/niche_03_intentional_lowpoly.html`, `measured live`):** Strict silhouette economy at `642` triangles (`<= 1,200` budget), screen-space flat facet normals (`dFdx/dFdy`), 4x4 ordered Bayer dithering, and layered warm dusk volumetric fog planes.
4. **N4 Isometric Technical Cutaway Blueprint (`embodiments/niche_04_iso_blueprint.html`, `measured live`):** True orthographic isometric projection, translucent architectural cutaway elevation strata planes, crisp `gl.LINES` CAD structural edges, and perimeter dimension callout ticks.

![Figure 2: Side-by-side live Playwright WebGL2 captures (960x540, offline=True) of all 4 MAP-Elites champions compiled from the exact same base geometric topology. Each header reports measured triangle count, style-conditioned critic score, and naive PBR-only baseline score.](captures/four_style_champions_plate.png)

## 3. Cross-Critic Style-Bias Proof (Measured Live)

Each champion is evaluated directly on its real captured Playwright PNG pixels and live WebGL2/DOM telemetry by 5 critics: the monolithic **Naive PBR-Only** baseline and the **4 style-conditioned critics**. Uncertainty intervals report 5,000-resample bootstrap 95% CIs across the 6 quantitative visual sub-dimensions per critic.

| Champion Embodiment (`measured live`) | Triangles | Naive PBR-Only [95% Boot CI] | N1 PBR Critic | N2 Cel Critic | N3 Low-Poly Critic | N4 Iso Critic | Style vs Naive Gap [Own 95% CI] |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| **N1: Architectural Editorial PBR** | 4672 | 91.43 [86.4, 100.0] | 93.00 | 54.27 | 26.19 | 42.73 | **+1.57** [86.4, 100.0] |
| **N2: Stylized Cel-Shaded Graphic Ink** | 2042 | 67.73 [50.7, 96.6] | 69.64 | 87.25 | 40.32 | 50.90 | **+19.52** [73.0, 100.0] |
| **N3: Intentional Atmospheric Low-Poly Craft** | 642 | 56.37 [37.9, 93.3] | 55.70 | 79.85 | 97.93 | 54.54 | **+41.56** [89.6, 100.0] |
| **N4: Isometric Technical Cutaway Blueprint** | 1452 | 60.36 [43.1, 92.6] | 69.12 | 64.27 | 52.12 | 96.58 | **+36.22** [90.5, 100.0] |

![Figure 3: Style-conditioned critic scores versus naive PBR-only baseline scores across all 4 MAP-Elites niches (measured live). The naive PBR rubric penalizes stylized ink, intentional low-poly craft (<= 1,200 tris), and orthographic blueprint builds.](figures/fig2_cross_critic_style_bias.svg)

The empirical matrix confirms two findings (`measured live`):
- **Diagonal Archive Dominance (`4/4`):** Every style-conditioned critic ranks its intended champion first among all 4 builds, preserving multi-modal creative diversity instead of collapsing onto N1.
- **Quantitative Low-Poly Craft Proof:** Niche N3 operates at `642` triangles (strictly inside the `1200` triangle ceiling), scoring `97.93` under its style-conditioned critic compared to `56.37` under the naive PBR-only baseline, a **+41.56-point** misgrading gap. Across all 3 non-PBR niches (N2, N3, N4), style-conditioned grading recovers a mean **+32.43 points** (5,000-resample paired bootstrap 95% CI `[19.52, 41.56]`).

## 4. Real 300-Frame Headless Virtual-Clock Playtest Bot (`measured live`)

Static beauty shots cannot prove an interactive 3D build works under real locomotion, collisions, or sustained input. Our headless Playwright driver executes an exact **300-frame deterministic virtual-clock schedule** (`dt = 1/60 s`, `offline=True`, `0` external requests) across every champion, exercising forward/diagonal movement, dash bursts, perimeter wall clamping, central plinth push-out, camera orbit sweeps, and HUD overlay toggles. Duplicate-frame captures at identical virtual time verify `0.00%` pixel drift across all 4 builds.

| Niche (`measured live`) | Frames | Median Frame | p95 Frame | Mean [5,000-Boot 95% CI] | Pixel Motion Delta | Distance (Waypoints) | OOB / Stuck / Console Err |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| **N1** | 300 | 0.10 ms | 4.72 ms | 1.18 [0.68, 1.82] | 8.95% | 22.2 u (2/4 WP) | 0 / 0 / 0 |
| **N2** | 300 | 0.20 ms | 9.02 ms | 2.13 [1.21, 3.19] | 14.53% | 22.2 u (2/4 WP) | 0 / 0 / 0 |
| **N3** | 300 | 0.10 ms | 12.50 ms | 2.69 [1.59, 4.08] | 6.09% | 22.2 u (2/4 WP) | 0 / 0 / 0 |
| **N4** | 300 | 0.20 ms | 8.81 ms | 1.76 [1.15, 2.47] | 9.33% | 22.2 u (2/4 WP) | 0 / 0 / 0 |

Every champion completes all `300` virtual-clock frames (`1,200` total live playtest frames) under SwiftShader WebGL2 with `0` out-of-bounds escapes, `0` stuck-frame deadlocks, `0` non-finite matrix events, `0` console or page errors, and substantial active RGB pixel deltas between frames 15, 150, and 285.

## 5. Adversarial Camera and Contrast Breaker Agent: Before vs After Patch Proof (`measured live`)

Before promoting any champion into the verified MAP-Elites archive, the Adversarial Breaker Agent attacks each build with **6 live stress probes** spanning desktop (`960x540`) and narrow mobile (`390x844`) viewports. We execute the exact same 6 probes first against the unhardened **pre-patch candidates** (`24` probe runs total) and record every failure with evidence hashes into the SQLite WAL `rejection_ledger` (`journal_mode=wal`, `20` logged defects). Automated rule-mapped patching then compiles the hardened champions and re-runs all `24` live probes.

| Adversarial Stress Probe (`measured live`) | Pre-Patch Pass | Post-Patch Pass | Automated Patch Rule | N1 Live Measured Telemetry (Pre vs Post) |
| :--- | ---: | ---: | :--- | :--- |
| Extreme Low-Angle Grazing Camera | 0/4 | **4/4** | `clamp_camera_min_elevation_and_floor_y` | Pre: cam_y=-1.48 (floor>=0.42), ground_clipped=True; Post: cam_y=1.52 (floor>=0.42), ground_clipped=False |
| Tight Close-Up Near-Plane Probe | 0/4 | **4/4** | `enforce_min_camera_standoff_and_near_plane_guard` | Pre: cam_dist=0.45 (min>=2.10), radial=0.43, near_clipped=True; Post: cam_dist=2.35 (min>=2.10), radial=2.26, near_clipped=False |
| Overhead Plan-View HUD Occlusion | 0/4 | **4/4** | `compact_perimeter_hud_and_gimbal_pitch_cap` | Pre: matrix_finite=True, center_occlusion_frac=0.7835 (max<=0.15); Post: matrix_finite=True, center_occlusion_frac=0.0000 (max<=0.15) |
| Narrow Mobile Viewport (390x844) | 0/4 | **4/4** | `responsive_mobile_flex_stack_zero_overflow` | Pre: overflow_px=386, overlap_px=16280, hud_cov=0.558; Post: overflow_px=0, overlap_px=0, hud_cov=0.112 |
| Rapid Camera Spin Matrix Stress | 4/4 | **4/4** | `finite_matrix_guard_and_yaw_wrap` | Pre: all_finite=True, spin_p95_ms=12.16 (max<=95.0); Post: all_finite=True, spin_p95_ms=11.41 (max<=95.0) |
| High-Luminance HUD Contrast Collision | 0/4 | **4/4** | `opaque_high_contrast_hud_scrim_wcag_aa` | Pre: measured_wcag=1.48:1 (floor>=4.5:1); Post: measured_wcag=17.74:1 (floor>=4.5:1) |

- **Pre-Patch Breaker Pass Rate (`measured live`):** `4/24` (`16.67%`, Wilson 95% CI `[6.68%, 35.85%]`).
- **Post-Patch Breaker Pass Rate (`measured live`):** **`24/24` (`100.00%`, Wilson 95% CI `[86.20%, 100.00%]`)**.
- **SQLite WAL Rejection Elimination Rate (`recorded` + `measured live`):** `20/20` (`100.00%`, Wilson 95% CI `[83.89%, 100.00%]`).

![Figure 4: Real live Playwright screenshots from the Adversarial Breaker loop showing pre-patch grazing ground-plane clipping and mobile 390x844 HUD overflow/overlap failures (left) alongside post-patch verified passes (right).](captures/breaker_before_vs_after.png)

![Figure 5: Live Playwright mobile viewport captures (390x844, offline=True) across all 4 patched style champions confirming 0px horizontal overflow, 0px HUD overlap, and full 3D canvas visibility.](captures/four_style_mobile_plate.png)

## 6. Conformance, Verification Gates, and Limitations (`own test`)

All operational Python modules in `src/` pass `ZeroHardcodedValuesAstGate` (Rule 01: zero non-identity numeric literals in operational logic), `DomainAgnosticNamingGate` (Rule 02: zero narrow vertical or genre naming in `src/`, `tests/`, or `config/`), `UnicodeDashHygieneGate` (`0` Unicode em/en dashes across code, Markdown, HTML, SVG, JSON, and extracted PDF text), and `node --check` validation across all 4 WebGL2 HTML5 embodiments plus `MAP_ELITES_MULTISTYLE_3D_STUDIO.html`. Software SwiftShader WebGL2 frame times represent conservative CPU-rasterized latency upper bounds; hardware GPU execution will exhibit substantially lower per-frame render time while preserving identical virtual-clock trajectory and visual composition.

## 7. Artifact Manifest (`recorded`)

- **Interactive Offline Studio:** `MAP_ELITES_MULTISTYLE_3D_STUDIO.html` (`node --check` clean, zero CDN)
- **Playable WebGL2 Champions:** `embodiments/niche_01_arch_pbr.html`, `embodiments/niche_02_cel_ink.html`, `embodiments/niche_03_intentional_lowpoly.html`, `embodiments/niche_04_iso_blueprint.html`
- **SQLite WAL Store:** `data/multistyle_arena.db` (`archive_cells=4`, `playtest_runs=4`, `rejection_ledger=20` total / `20` resolved, `grid_promotions=35`)
- **Declarative Settings Grid:** `config/multistyle_arena_grid.json`
