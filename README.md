<div align="center">

# lz-skills

**Structured Engineering Skills for AI Coding Agents**

[![Agent Skills v1](https://img.shields.io/badge/Spec-Agent_Skills_v1-09090B?style=for-the-badge)](https://agentskills.io/specification)
[![skills.sh](https://img.shields.io/badge/Install-npx_skills-EB5A36?style=for-the-badge&logo=vercel&logoColor=white)](https://skills.sh)
[![Validate CI](https://img.shields.io/github/actions/workflow/status/lutfi-zain/lz-skills/validate.yml?branch=main&style=for-the-badge&logo=githubactions&label=CI)](https://github.com/lutfi-zain/lz-skills/actions/workflows/validate.yml)
[![License: MIT](https://img.shields.io/badge/License-MIT-F2F4F6?style=for-the-badge)](./LICENSE)

[![Python Stdlib](https://img.shields.io/badge/Validator-Python_3.9%2B_Stdlib-3776AB?style=for-the-badge&logo=python&logoColor=white)](#decision-board-and-zero-server-cli)
[![Zero Server HTML](https://img.shields.io/badge/UI_Board-file%3A%2F%2F_Standalone-EB5A36?style=for-the-badge&logo=html5&logoColor=white)](#decision-board-and-zero-server-cli)
[![GitHub Last Commit](https://img.shields.io/github/last-commit/lutfi-zain/lz-skills?style=for-the-badge&color=1C1D21)](https://github.com/lutfi-zain/lz-skills/commits/main)
[![GitHub Repo Size](https://img.shields.io/github/repo-size/lutfi-zain/lz-skills?style=for-the-badge&color=141517)](https://github.com/lutfi-zain/lz-skills)

[![Antigravity](https://img.shields.io/badge/Agent-Antigravity-09090B?style=flat-square)](#installation)
[![Claude Code](https://img.shields.io/badge/Agent-Claude_Code-7C58C3?style=flat-square)](#installation)
[![Codex](https://img.shields.io/badge/Agent-Codex-10A37F?style=flat-square)](#installation)
[![Pi](https://img.shields.io/badge/Agent-Pi-EB5A36?style=flat-square)](https://github.com/earendil-works/pi)
[![OpenCode](https://img.shields.io/badge/Agent-OpenCode-1C1D21?style=flat-square)](#installation)

[Installation](#installation) | [Available Skills](#available-skills) | [How lz-software-factory-lite Works](#how-lz-software-factory-lite-works) | [How lz-ui-factory Works](#how-lz-ui-factory-works) | [Verification](#verification) | [Contributing](#contributing)

</div>

---

## What this repository provides

Prompt-first coding workflows frequently skip product scope boundaries, responsive edge states, foreign-key indexing, tenant isolation, and monitoring until bugs force late rewrites. `lz-skills` packages reusable skills conforming to the open [Agent Skills specification](https://agentskills.io/specification) so coding agents run structured workspace discovery, live documentation lookups, multi-screen prototyping, and contract verification alongside implementation.

<p align="center">
  <img src="./.github/assets/decision-board-preview.png" alt="Interactive HTML Decision Selector preview showing two-step stack and library selection" width="880" />
</p>

## Installation

Install all skills in this repository via `skills.sh`:

```bash
npx skills add lutfi-zain/lz-skills
```

Install an individual skill:

```bash
npx skills add lutfi-zain/lz-skills --skill lz-software-factory-lite
npx skills add lutfi-zain/lz-skills --skill lz-ui-factory
```

## Available Skills

| Skill | Purpose | Entry | Reference Docs |
|---|---|---|---|
| [**lz-software-factory-lite**](./skills/lz-software-factory-lite/README.md) | 8-pillar greenfield planner and build guide with non-linear entry, a per-pillar research and specialist gate, OTel-native observability selection, standalone `file://` Decision Boards, schema validator, Cloudflare edge track, and ADRs | `/lz-software-factory-lite` | [SKILL.md](./skills/lz-software-factory-lite/SKILL.md) |
| [**lz-ui-factory**](./skills/lz-ui-factory/README.md) | Production frontend design engineering (UI/motion audits, Scout/Subtract/Audit motion ops, primitives, choreography, 60fps/CLS fixes) and greenfield/brownfield product discovery via a playable offline board or connected design canvas | `/lz-ui-factory` | [SKILL.md](./skills/lz-ui-factory/SKILL.md) |

## How lz-software-factory-lite Works

Most builders already know part of their stack before opening a repository. Rather than forcing a rigid wizard, the workflow inspects your existing codebase first, locks completed pillars, and focuses only on open gaps across 8 software engineering pillars.

```mermaid
flowchart TD
    START(["/lz-software-factory-lite"]) --> SCAN["Step 0: Scan Workspace & Build 8-Pillar Gap Matrix"]
    SCAN --> INTERVIEW["Step 1: Frontier Clarification Interview"]
    INTERVIEW --> DOCS["Step 2: Per-Pillar Research & Specialist Gate"]
    DOCS --> BOARD["Step 3: Validate JSON & Open file:// Decision Board"]
    BOARD --> ADR["Step 4: Contract Docs & Conditional ADRs"]
    ADR --> HANDOFF["Step 4.5: Prototype Validation & OpenSpec Handoff"]
    HANDOFF --> SLICE["Step 5: Vertical-Slice Build, Hardening & Living Docs"]

    style START fill:#09090B,stroke:#EB5A36,color:#F2F4F6
    style BOARD fill:#141517,stroke:#EB5A36,color:#F2F4F6
    style SLICE fill:#1C1D21,stroke:#F2F4F6,color:#F2F4F6
    style HANDOFF fill:#141517,stroke:#EB5A36,color:#F2F4F6
```

Step 2 runs every time a pillar activates, not once at the start: each pillar records a research log in `.factory/research/<pillar>.md` with verified official URLs, check dates, and the specialist skill or MCP it used. When a UI flow is unproven, Step 4.5 sends the contract documents through `lz-ui-factory` (freezing the approved included product page inventory `{id, role, route, states}` in `scope.json` with 1:1 parity against rendered pages) and then `openspec-propose`, carrying Non-Goals and excluded surfaces (with authority and reason) from `docs/PRD.md` and prototype `brief.md` into `openspec/changes/<change-name>/proposal.md` before Step 5 begins.

Each pillar tracks a dedicated contract artifact and engineering standard:

| Pillar | What gets decided and built | Main outputs |
|---|---|---|
| `01` PRD & Information Architecture | Primary problem, roles, MVP cut line, entities, routes, visible navigation | `docs/PRD.md`, `docs/IA.md`, `GLOSSARY.md` |
| `02` Design System & UI Craft | `DESIGN.md` derived from a verified reference, OKLCH contrast tokens, 5-step type scale, tabular numerals, component boundaries | `DESIGN.md` |
| `03` System Architecture, Data Model & UML | System topology, PostgreSQL or D1/SQLite DDL, explicit FK indexes, tenant isolation parity, 5 UML views, ADRs | `docs/ARCHITECTURE.md`, `docs/adr/` |
| `04` Backend Resilience & Seams | Deep module seams, transactional outbox, atomic counters, client deadlines | Domain services and DTO boundaries |
| `05` Frontend Craft & State Integrity | Parallel loaders, `AbortController` guards, submit locks, reduced motion, `data-track` contract, `390px` floor | Accessible routes and form states |
| `06` Security, Tenant Isolation & AppSec | `Argon2id` auth, CSP/CORS, `FORCE RLS` or D1/SQLite tenant seam, SSRF IP pinning, masked logs | Auth middleware, RLS SQL or tenant query seam, `.env.example` |
| `07` Observability, Testing & CI/CD | OTel traces with W3C `traceparent`, frontend errors with private source maps, `objek-aksi` funnels, stack decision matrix, seam TDD, Playwright + CI checks | OTel setup, error reporter, analytics, test suite, `.github/workflows/` |
| `08` Infrastructure, Deployment & Living Docs | HTTPS reverse proxy with `SIGTERM` drain on VPS, or Cloudflare Workers/Pages with `wrangler.jsonc` and `wrangler rollback`, expand-contract rollouts, `AGENTS.md` | `docs/DEPLOYMENT.md`, `AGENTS.md` |

## How lz-ui-factory Works

`lz-ui-factory` operates in two modes without forcing a full canvas board on focused tasks. For granular frontend work, it delivers UI and motion diff reviews, codebase motion operations (*Scout*, *Subtract*, and 8-category *Audit* with self-contained plans), accessible primitives and Reanimated 4 or web choreography, 7-step dropped-frame and CLS fixes, or isolated variant/parameter tuning aids. For unproven greenfield or brownfield flows, it walks through discovery, freezes `scope.json` (with 1:1 parity against rendered pages) and `board.json` across default/resting and recovery states (`empty`, `loading`, `error`, or justified `exceptions`), renders desktop and `390px` mobile screens onto an offline playable canvas (or connected FigCraft, Figma, or Doop canvas), runs `Audit DOM`, and syncs verified tokens and contracts back into `DESIGN.md` and OpenSpec.

```mermaid
flowchart LR
    UI["UI Diff, Motion, or Component Task"] --> ENG["Granular Engineering & Audit"]
    BRIEF["Brief or Existing Routes"] --> INTERVIEW["Discovery Interview"]
    INTERVIEW --> COMPARE["Compare Directions & Mix"]
    COMPARE --> BOARD["scope.json & board.json"]
    BOARD --> CANVAS["Playable Board / Design Canvas"]
    CANVAS --> VERIFY["Audit DOM, DESIGN.md & OpenSpec Handoff"]

    style UI fill:#141517,stroke:#EB5A36,color:#F2F4F6
    style ENG fill:#1C1D21,stroke:#F2F4F6,color:#F2F4F6
    style BRIEF fill:#09090B,stroke:#F2F4F6,color:#F2F4F6
    style BOARD fill:#141517,stroke:#EB5A36,color:#F2F4F6
    style VERIFY fill:#1C1D21,stroke:#F2F4F6,color:#F2F4F6
```

## Decision Board and Zero-Server CLI

The Python 3 tools embed their data directly in standalone HTML so the previews work over `file://` without a local server.

```bash
# Decision Selector HTML bundle
python3 skills/lz-software-factory-lite/scripts/validate_decision_json.py \
  skills/lz-software-factory-lite/assets/decision-data.example.json \
  --out /tmp/decision-index.html

# Playable prototype with responsive screens
python3 skills/lz-ui-factory/scripts/board.py \
  skills/lz-ui-factory/assets/board.json \
  --out /tmp/shift-review.html \
  --handoff /tmp/shift-handoff.json
```

## Verification

Every commit runs CI checks in [validate.yml](./.github/workflows/validate.yml) validating frontmatter metadata, relative paths, JSON Schema compliance, unit tests across all skills, static HTML assembly, dash-free prose rules, and headless browser E2E checks:

```bash
python3 -m unittest discover -s skills/lz-software-factory-lite/scripts -p "test_*.py" -v
python3 -m unittest discover -s skills/lz-ui-factory/scripts -p "test_*.py" -v
python3 scripts/validate_repo.py
```

## Contributing

1. Fork this repository and create your folder under `skills/<kebab-case-name>/`.
2. Follow the frontmatter and standalone link rules in [AGENTS.md](./AGENTS.md).
3. Run the relevant `unittest` discovery suites and `python3 scripts/validate_repo.py` before opening a pull request.

## License

MIT License. See [LICENSE](./LICENSE).
