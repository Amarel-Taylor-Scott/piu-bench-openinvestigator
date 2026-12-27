---
document_class: "Volume 50 | Live Discovery Radar & Public Org Brain Technical Report"
title: "Live GitHub Harness-Fork, Vibecoded AI/ML/3D Project, and Directory Discovery Radar with Pre-Scored Teleion Intel Publication"
subtitle: "Stratified 32-Dork Query Architecture, Live Velocity Ranking, 15 External Discovery Feeds, and Live /bits/check Publication Ledger"
authors: "Teleion Research Engineering (Autonomous Discovery & Verification Suite)"
date: "2026-12-26"
metadata_rows:
  - "Live Corpus Scope [measured live]:: 250 unique GitHub repositories (29 active forks, 11.6% [Wilson 95% CI 8.2%, 16.16%]) across 7 discovery lanes"
  - "Search Dorks & Directories [recorded]:: 32 curated GitHub Search dorks (21 live stratified queries) + 15 external live public directories"
  - "Live /bits/check Quality [measured live]:: Mean 87.17/100 (Bootstrap 95% CI [86.67, 87.62]) across 42 promoted non-duplicate bits"
  - "Live Publication Receipt [measured live]:: 42 submitted via POST /bits | /mine.json: 0 shown, 42 waiting, 0 refused"
  - "Grid Cell & Reproducibility [recorded]:: cell-gen1-live-stratified-radar-v1 (SHA-256 prefix 8799b5bc0a5c2ccc) | Zero-Hardcoded AST & Domain-Agnostic Gates Passed"
abstract: "Rapid iteration across coding agent harnesses, late-2026 vibecoded AI tools, 3D/WebGL2 MCP bridges, open-weights RLVR training frameworks, and self-hosted business software outpaces static software catalogs. This report documents a repeatable, grid-governed discovery radar executing 21 stratified live GitHub Search API queries (from a 32-dork multi-lane library) paired with 15 external discovery directories. The live crawl collected 250 unique deduplicated repositories (29 active forks), achieving a mean composite discovery score of 65.64/100 (Bootstrap 95% CI [63.59, 67.72]) and a mean velocity of 116.35 stars/day (Bootstrap 95% CI [82.44, 159.15]). Every candidate bit was pre-scored live via POST /bits/check (84/85 valid, mean selected score 87.17/100), deduplicated against existing public graph records, and submitted live to intel.teleionlabs.com (42 submitted; /mine.json verified 0 shown, 42 waiting, 0 refused) under strict credential silence and wording hygiene."
---

# 1. Architecture, Grid Governance, and Discovery Methodology

The discovery radar separates declarative query and scoring policy from operational execution through a multi-dimensional `NodeGrid` specification (`config/discovery_dorks_grid.json`). All lane quotas, GitHub Search rate-pacing intervals, velocity scoring weights, promotion thresholds, and publication page geometry are resolved from validated `ParameterBounds` cells tracked through `GridLedger` (`represented` -> `applicable` -> `proposed` -> `dispatched` -> `evaluated` -> `verified` -> `promoted`). No arbitrary numeric scalars appear inside operational Python modules, enforced mechanically by `ZeroHardcodedValuesAstGate`, while `DomainAgnosticNamingGate` enforces universal system naming across source files, tests, and schemas.

Live GitHub acquisition runs exclusively through authenticated `gh api search/repositories` calls with polite spacing (2.2s between queries, 21 queries total, `per_page=15`), staying well below GitHub's 30 requests/minute Search API ceiling. No local Ollama inference, no Colab GPUs, and no scraping of private profiles are used. Every repository receives a composite Discovery Score in `[0, 100]` combining log-scaled star velocity (`stars_per_day`, weight 34), exponential push freshness (`days_since_push` with 30-day half-life, weight 26), log-scaled total stars (weight 22), fork-to-star ratio (weight 10), open license clarity (4 points), active fork status (3 points), and cross-lane overlap bonus (up to 8 points).

# 2. Stratified 7-Lane Live Discovery Results [measured live]

Across 21 live queries (`21/21` succeeded, `315` raw hits), deduplication yielded **250 unique public repositories**, including **29 active community forks** (11.6%, Wilson 95% CI [8.2%, 16.16%]). Explicit open licenses appear on 236/250 repositories (94.4%, Wilson 95% CI [90.82%, 96.64%]), and 210/250 were pushed within 30 days (84.0%, Wilson 95% CI [78.95%, 88.02%]).

| Lane | Primary Repos | Forks (Wilson 95% CI) | Licensed % | Fresh <=30d % | Mean Score (Boot 95% CI) | Mean Stars/Day |
|---|---:|---:|---:|---:|---:|---:|
| L1: Harness Forks | 44 | 29 (65.9% [51.1, 78.1]) | 90.9% | 63.6% | 51.7 [45.7, 57.8] | 72.65 |
| L2: Vibecoded AI | 36 | 0 (0.0% [0.0, 9.6]) | 97.2% | 88.9% | 77.3 [73.8, 80.5] | 428.18 |
| L3: 3D & Bridges | 39 | 0 (0.0% [0.0, 9.0]) | 97.4% | 92.3% | 71.3 [66.6, 75.6] | 72.60 |
| L4: MCP & Graphs | 26 | 0 (0.0% [0.0, 12.9]) | 96.2% | 88.5% | 67.4 [63.1, 71.8] | 59.95 |
| L5: RLVR & Evals | 34 | 0 (0.0% [0.0, 10.2]) | 97.1% | 76.5% | 64.6 [60.8, 68.2] | 68.05 |
| L6: Meta-Directories | 43 | 0 (0.0% [0.0, 8.2]) | 86.0% | 88.4% | 58.4 [54.3, 62.3] | 36.70 |
| L7: SMB Workflows | 28 | 0 (0.0% [0.0, 12.1]) | 100.0% | 96.4% | 75.4 [71.7, 78.8] | 78.36 |
| **Overall Total [measured live]** | **250** | **29 (11.6% [8.2, 16.2])** | **94.4%** | **84.0%** | **65.6 [63.6, 67.7]** | **116.35** |

![Figure 1: Stratified live repository discovery volume, active fork count, and mean discovery score across lanes L1 through L7 (measured live via gh api search/repositories).](figures/fig1_lane_distribution_velocity.svg)

# 3. Top 10 Highest-Velocity Live Discoveries [measured live]

Ranking by `stars_per_day` surfaces late-2026 breakout releases alongside rapidly growing forks and active self-hosted tools rather than legacy multi-year repositories. Table 2 lists the ten fastest-accelerating repositories verified live during the crawl.

| Rank | Lane | Repository | Fork | Stars | Forks | Stars/Day | Push Age | License | Score |
|---:|---|---|---|---:|---:|---:|---:|---|---:|
| 1 | L2 | `walidboulanouar/freefall` | No | 44,713 | 7,388 | 3440.12 | 0.8d | MIT | 88.5 |
| 2 | L1 | `deepseek-ai/deepseek-harness` | No | 300,821 | 37,929 | 2203.78 | 1.3d | MIT | 92.5 |
| 3 | L2 | `wrong-nebula/sculta` | No | 39,683 | 3,063 | 1572.00 | 2.7d | GPL-3.0 | 88.3 |
| 4 | L2 | `ccch1mneyyy/dsh-Go` | No | 80,320 | 3,355 | 1261.71 | 1.2d | AGPL-3.0 | 85.8 |
| 5 | L2 | `Ebony-Vinyl/dsh-our-free-model` | No | 102,212 | 3,005 | 1083.66 | 0.8d | Custom Open License | 86.1 |
| 6 | L2 | `Niko1221/Strata` | No | 69,867 | 7,858 | 740.86 | 2.2d | MIT | 90.7 |
| 7 | L2 | `BaaRai/ARTEX` | No | 54,071 | 19,387 | 674.92 | 0.8d | AGPL-3.0 | 98.1 |
| 8 | L2 | `heydamir/unslop` | No | 34,138 | 2,296 | 575.23 | 1.3d | CC-BY-4.0 | 84.8 |
| 9 | L2 | `yetone/magpie` | No | 52,601 | 5,025 | 551.85 | 0.8d | MIT | 86.8 |
| 10 | L7 | `odysseus-dev/odysseus` | No | 96,572 | 2,148 | 458.96 | 1.1d | AGPL-3.0 | 85.6 |

![Figure 2: Log-scaled relationship between total GitHub stars and daily star velocity across all live discoveries; diamond markers highlight active community forks (measured live).](figures/fig2_velocity_freshness_scatter.svg)

# 4. Curated 32-Dork Library and 15 External Discovery Feeds [recorded]

The declarative dork library defines 32 reusable GitHub Search queries spanning harness forks (`L1`), late-2026 vibecoded AI applications (`L2`), 3D/WebGL2/Blender/Godot bridges (`L3`), MCP servers and memory graphs (`L4`), open-weights RLVR/GRPO/MoE tooling (`L5`), meta-directories (`L6`), and self-hosted operator workflows (`L7`). Table 3 records the 21 live-executed dorks and their measured yield; all 32 dorks are available for 1-click copy in the companion Radar Explorer Studio HTML.

| ID | Lane | Curated Query Title | Mode | GitHub Matches | Returned | New Unique |
|---|---|---|---|---:|---:|---:|
| D01 | L1 | Active Forks of OpenCode, Pi-Mono, Cline & Roo-Code | Live | 182 | 15 | 15 |
| D02 | L1 | Active Forks of Aider, OpenHands, Goose, Claude-Code & Codex | Live | 378 | 15 | 14 |
| D03 | L1 | Custom Plugins & Extensions for OpenCode, Claude-Code, Cline & Roo-Code | Live | 12,264 | 15 | 15 |
| D04 | L1 | Letta, MemGPT, Aider & OpenHands Bridges and Adapters | Catalog | ready | - | - |
| D05 | L1 | Late-2026 Codex, Goose & Pi-Mono Multi-Agent Orchestrators | Catalog | ready | - | - |
| D06 | L2 | Late-2026 Vibecoded & Local-First AI Applications | Live | 10,335 | 15 | 14 |
| D07 | L2 | Browser-Use, Computer-Use & Desktop Automation Agents | Live | 817 | 15 | 14 |
| D08 | L2 | Voice Agents, Generative UI & Multimodal AI Workspaces | Live | 7,914 | 15 | 8 |
| D09 | L2 | Breakout Q4-2026 AI Agent Repositories | Catalog | ready | - | - |
| D10 | L2 | Self-Hosted Indie AI Copilots & Personal Assistants | Catalog | ready | - | - |
| D11 | L3 | Blender-MCP & Godot-MCP AI 3D Engine Bridges | Live | 9,190 | 15 | 13 |
| D12 | L3 | Late-2026 Three.js, WebGL2 & WebGPU Shader Playgrounds | Live | 255 | 15 | 14 |
| D13 | L3 | Procedural Mesh, 3D Generation & Gaussian Splatting Toolkits | Live | 2,543 | 15 | 12 |
| D14 | L3 | Active Forks of 3D Engines and Procedural Shader Toolkits | Catalog | ready | - | - |
| D15 | L4 | MCP Servers for Memory Graphs, SQLite & Neo4j Stores | Live | 6,794 | 15 | 0 |
| D16 | L4 | Late-2026 GraphRAG, Knowledge Graph & Agent Memory Engines | Live | 1,200 | 15 | 14 |
| D17 | L4 | Public-Data, OSINT, Research, Browser & Database MCP Servers | Live | 542 | 15 | 12 |
| D18 | L4 | Agent Skill Packs & MCP Registry Tooling | Catalog | ready | - | - |
| D19 | L4 | Active Forks of Popular MCP Servers | Catalog | ready | - | - |
| D20 | L5 | Late-2026 GRPO, RLVR & Post-Training Agent RL Frameworks | Live | 2,270 | 15 | 14 |
| D21 | L5 | vLLM, SGLang, Quantization & LoRA Inference Tooling | Live | 518 | 15 | 11 |
| D22 | L5 | LLM Evaluation Harnesses, Agent Benchmarks & Red-Teaming Suites | Live | 316 | 15 | 9 |
| D23 | L5 | Active Forks of GRPO, DPO, vLLM & SGLang | Catalog | ready | - | - |
| D24 | L6 | Awesome MCP, AI Agents & Harness Meta-Directories | Live | 116 | 15 | 14 |
| D25 | L6 | Awesome Self-Hosted, OSINT, Three.js & LLM Meta-Directories | Live | 57 | 15 | 15 |
| D26 | L6 | New Late-2026 Awesome AI, LLM, MCP & Coding Lists | Live | 547 | 15 | 14 |
| D27 | L6 | Directories of Open-Source & Self-Hosted Software Directories | Catalog | ready | - | - |
| D28 | L7 | Self-Hosted Open-Source Invoicing, Bookkeeping & Accounting | Live | 2,518 | 15 | 15 |
| D29 | L7 | Self-Hosted Open-Source CRM, Helpdesk & Appointment Scheduling | Live | 2,518 | 15 | 0 |
| D30 | L7 | Late-2026 Self-Hosted AI Workflow, Automation & Knowledge Base Tools | Live | 413 | 15 | 13 |
| D31 | L7 | Self-Hosted OCR, Receipt, Invoice & Compliance Document Pipelines | Catalog | ready | - | - |
| D32 | L7 | Self-Hosted Inventory, Payroll & ERP Suites | Catalog | ready | - | - |

To avoid single-platform blind spots, `data/external_directories_catalog.json` catalogs 15 external live public directories, APIs, and Google/Algolia search-operator hubs covering Hugging Face Trending Models/Spaces/Datasets, arXiv (`cs.AI`, `cs.SE`, `cs.CL`), Papers With Code, official and community MCP registries (Glama, Smithery), Awesome Self-Hosted, Show HN, Product Hunt, and live GitHub Pages 3D/vibecoded demo search dorks.

| ID | External Directory / Feed | Category | Primary Discovery Role |
|---|---|---|---|
| EXT01 | GitHub Trending Daily & Weekly Repositories | `code_trending` | Spot fastest-rising repositories and forks across all languages each week. |
| EXT02 | Hugging Face Trending Models | `open_weights` | Track newly released open-weights checkpoints, MoE models, and quantized releases. |
| EXT03 | Hugging Face Trending Spaces | `live_demos` | Discover interactive multimodal, 3D, voice, and vibecoded AI browser demos. |
| EXT04 | Hugging Face Trending Datasets | `datasets` | Find fresh RLVR, agent trajectory, tool-use, and evaluation corpora. |
| EXT05 | arXiv cs.AI Recent Papers | `research_feed` | Monitor daily AI agent, planning, and reasoning papers with companion code repos. |
| EXT06 | arXiv cs.SE Software Engineering Feed | `research_feed` | Track autonomous coding harness benchmarks, verification loops, and repository agents. |
| EXT07 | arXiv cs.CL Computation & Language Feed | `research_feed` | Track retrieval graphs, multilingual alignment, and post-training breakthroughs. |
| EXT08 | Papers With Code Latest Benchmarks & Repos | `benchmarks` | Pair SOTA leaderboard results directly with reproducible GitHub implementations. |
| EXT09 | Model Context Protocol Official Servers Index | `mcp_registry` | Canonical reference index of first-party and community MCP tool connectors. |
| EXT10 | Glama Open MCP Server Directory | `mcp_registry` | Searchable, security-scored catalog of hosted and local MCP servers. |
| EXT11 | Smithery MCP Registry & Package Hub | `mcp_registry` | One-command discovery and install manifests for MCP tools and skills. |
| EXT12 | Awesome Self-Hosted Master Software Directory | `meta_directory` | Exhaustive vetted catalog of zero-license-cost self-hosted software replacing paid SaaS. |
| EXT13 | Hacker News Show HN Live Search (Algolia) | `launch_feed` | Catch indie vibecoded launches, harness forks, and open-source tools on launch day. |
| EXT14 | Product Hunt AI & Open-Source Launches | `launch_feed` | Surface polished operator workflows, indie AI products, and creator launches. |
| EXT15 | Google Web Search Dork Hub: GitHub Pages 3D & Vibecoded Apps | `search_dork_hub` | Uncover live interactive demos, indie 3D playgrounds, and zero-login browser tools outside GitHub search. |

# 5. Live Pre-Scoring & Submission to intel.teleionlabs.com [measured live]

Before submitting any bit to `https://intel.teleionlabs.com`, the mapper constructs plain-English entries carrying exact verified star/fork/license/push-date metrics, explicit zero-cost (`$0`) open-source license value relative to recurring software subscriptions, multilingual search phrasings (`es`, `fr`, `de`), everyday `asked_as` questions, structured attributes, runnable usage commands, and typed graph connections (`built_on`, `compatible_with`, `alternative_to`, `organizes`). Every candidate is then evaluated live via read-only `POST /bits/check`.

| Publication Verification Metric | Measured Live Result | Provenance |
|---|---|---|
| Candidates Pre-Scored via POST /bits/check | 85 bits (84 valid, 98.8% Wilson 95% CI [93.6%, 99.8%]) | measured live |
| Existing Public Graph Duplicates Filtered Out | 16 duplicates skipped prior to submit | measured live |
| Promoted Batch /bits/check Value Score | Mean 87.17/100 (Bootstrap 95% CI [86.67, 87.62], median 87.00) | measured live |
| Live Batch Submission via POST /bits | 42 bits across 1 batch(es) (HTTP [200]) | measured live |
| Live /mine.json Verification Status | 0 shown (accepted), 42 waiting, 0 refused | measured live |
| Unauthenticated Public Search & MCP Probes | 5/5 HTTP 200 verified across `/items.json` and `/mcp` | measured live |

![Figure 3: Mean live /bits/check rubric scores across all seven quality dimensions and composite value score for the promoted submission batch (measured live).](figures/fig3_intel_check_scoreboard.svg)

## 5.1 Top 20 Promoted Public Graph Bits (Live /bits/check Scores)

| # | Lane | Bit Title | Kind | Value Score | Beyond | Action | Market |
|---:|---|---|---|---:|---:|---:|---:|
| 1 | L5 | llm.asm (alesha-pro/llm.asm): Open-Source Tool, 9,658 Stars, $0 Custom Open License | `tool` | 91.0 | 100 | 100 | 37 |
| 2 | L7 | multica (multica-ai/multica): Self-Hosted Business Tool, 61,895 Stars, $0 Custom Open License | `tool` | 89.0 | 98 | 100 | 65 |
| 3 | L7 | odysseus (odysseus-dev/odysseus): Self-Hosted Business Tool, 96,572 Stars, $0 AGPL-3.0 | `tool` | 89.0 | 98 | 100 | 65 |
| 4 | L7 | dify (langgenius/dify): Self-Hosted Business Tool, 163,778 Stars, $0 Custom Open License | `tool` | 89.0 | 98 | 100 | 65 |
| 5 | L5 | covex-neuron (Covex-Code/covex-neuron): Open-Source Tool, 3,435 Stars, $0 Apache-2.0 | `tool` | 89.0 | 98 | 100 | 52 |
| 6 | L5 | basalt (jesdga95/basalt): Open-Source Tool, 10,286 Stars, $0 MIT | `tool` | 89.0 | 98 | 100 | 52 |
| 7 | L7 | OpenBot (CopilotKit/OpenBot): Self-Hosted Business Tool, 16,883 Stars, $0 MIT | `tool` | 89.0 | 98 | 100 | 65 |
| 8 | L7 | SoduWork (mdiri-ai/SoduWork): Self-Hosted Business Tool, 10,360 Stars, $0 Custom Open License | `tool` | 89.0 | 98 | 100 | 65 |
| 9 | L7 | new-api (QuantumNous/new-api): Self-Hosted Business Tool, 54,262 Stars, $0 AGPL-3.0 | `tool` | 89.0 | 98 | 100 | 65 |
| 10 | L7 | immich (immich-app/immich): Self-Hosted Business Tool, 124,329 Stars, $0 AGPL-3.0 | `tool` | 89.0 | 98 | 100 | 65 |
| 11 | L7 | Octop (TencentCloud/Octop): Self-Hosted Business Tool, 14,056 Stars, $0 MIT | `tool` | 89.0 | 98 | 100 | 65 |
| 12 | L5 | Lyra (luka0x12/Lyra): Open-Source Tool, 2,082 Stars, $0 Apache-2.0 | `tool` | 89.0 | 98 | 100 | 52 |
| 13 | L5 | splash (incoai/splash): Open-Source Tool, 5,078 Stars, $0 Apache-2.0 | `tool` | 89.0 | 98 | 100 | 52 |
| 14 | L2 | sculta (wrong-nebula/sculta): Open-Source Tool, 39,683 Stars, $0 GPL-3.0 | `tool` | 87.0 | 100 | 100 | 37 |
| 15 | L4 | mail (flectar/mail): MCP Server & Connector, 5,585 Stars, $0 AGPL-3.0 | `mcp_server` | 87.0 | 100 | 92 | 44 |
| 16 | L4 | apify-mcp-server (apify/apify-mcp-server): MCP Server & Connector, 22,652 Stars, $0 MIT | `mcp_server` | 87.0 | 100 | 92 | 57 |
| 17 | L3 | headroom (headroomlabs-ai/headroom): Open-Source Tool, 82,639 Stars, $0 Apache-2.0 | `tool` | 87.0 | 98 | 100 | 52 |
| 18 | L2 | Strata (Niko1221/Strata): Open-Source Tool, 69,867 Stars, $0 MIT | `tool` | 87.0 | 98 | 100 | 52 |
| 19 | L3 | gods-eye-view (bilawalsidhu/gods-eye-view): Open-Source Tool, 70,267 Stars, $0 Custom Open License | `tool` | 87.0 | 98 | 100 | 52 |
| 20 | L2 | freefall (walidboulanouar/freefall): Open-Source Tool, 44,713 Stars, $0 MIT | `tool` | 87.0 | 98 | 100 | 52 |

# 6. Hygiene Guarantees, Limitations, and Repeatable Execution

Every generated artifact, submitted bit, JSON receipt, HTML dashboard, and PDF page passes automated verification in `tests/test_discovery_radar.py`: zero hardcoded operational numeric literals (Rule 01 AST), universal domain-agnostic module and schema names (Rule 02), zero em or en dashes (`U+2014`, `U+2013`), zero banned wording patterns, zero private people or PII, and strict credential silence (sender authentication state is persisted exclusively inside a `chmod 600` local user config file outside the workspace and never written to logs, receipts, or reports).

**Scope & Honest Limitations [recorded]:** GitHub Search API caps each query call at 15 top-starred matches in this polite 21-query sweep to protect account standing (North Star Article NS-10). Fork star counts reflect independent stargazers on the fork rather than parent repo stars, so newly diverged high-craft forks with fewer than 3 stars require follow-up queries by push recency. Public graph bits queued in `waiting` state clear asynchronously as the server verifies each linked page; outside-world usage metrics remain tracked strictly from external server evidence (NS-01).

**Repeatable 1-Command Execution:** Re-run the complete pipeline (live crawl, velocity scoring, `/bits/check` preflight, live publication, Studio HTML build, and Volume 50 Booktabs PDF compilation) via `python3 scripts/run_discovery_radar.py --mode full` (or `--mode build` to rebuild Studio HTML and PDF from cached live JSONL).
