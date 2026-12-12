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

[Installation](#installation) | [Available Skills](#available-skills) | [How lz-software-factory-lite Works](#how-lz-software-factory-lite-works) | [How lz-prototype-canvas Works](#how-lz-prototype-canvas-works) | [Verification](#verification) | [Contributing](#contributing)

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
npx skills add lutfi-zain/lz-skills --skill lz-prototype-canvas
```

## Available Skills

| Skill | Purpose | Entry | Reference Docs |
|---|---|---|---|
| [**lz-software-factory-lite**](./skills/lz-software-factory-lite/README.md) | 8-pillar greenfield planner and build guide with non-linear entry, live docs lookup, standalone `file://` Decision Boards, schema validator, and ADRs | `/lz-software-factory-lite` | [SKILL.md](./skills/lz-software-factory-lite/SKILL.md) |
| [**lz-prototype-canvas**](./skills/lz-prototype-canvas/README.md) | Socratic user prototype interview, exploratory direction harnesses, OKLCH craft physics, Zero-CLS stress testing, and full-app infinite canvas assembly paired with FigCraft, Figma MCP, and Doop MCP | `/lz-prototype-canvas` | [SKILL.md](./skills/lz-prototype-canvas/SKILL.md) |

## How lz-software-factory-lite Works

Most builders already know part of their stack before opening a repository. Rather than forcing a rigid wizard, the workflow inspects your existing codebase first, locks completed pillars, and focuses only on open gaps across 8 software engineering pillars.

```mermaid
flowchart TD
    START(["/lz-software-factory-lite"]) --> SCAN["Step 0: Scan Workspace & Build 8-Pillar Gap Matrix"]
    SCAN --> INTERVIEW["Step 1: Frontier Clarification Interview"]
    INTERVIEW --> DOCS["Step 2: Live Official Docs Verification"]
    DOCS --> BOARD["Step 3: Validate JSON & Open file:// Decision Board"]
    BOARD --> ADR["Step 4: Contract Docs & Conditional ADRs"]
    ADR --> SLICE["Step 5: Vertical-Slice Build, Hardening & Living Docs"]

    style START fill:#09090B,stroke:#EB5A36,color:#F2F4F6
    style BOARD fill:#141517,stroke:#EB5A36,color:#F2F4F6
    style SLICE fill:#1C1D21,stroke:#F2F4F6,color:#F2F4F6
```

Each pillar tracks a dedicated contract artifact and engineering standard:

| Pillar | What gets decided and built | Main outputs |
|---|---|---|
| `01` PRD & Information Architecture | Primary problem, roles, MVP cut line, entities, routes, visible navigation | `docs/PRD.md`, `docs/IA.md`, `GLOSSARY.md` |
| `02` Design System & UI Craft | OKLCH contrast tokens, 5-step type scale, tabular numerals, component boundaries | `DESIGN.md` |
| `03` System Architecture, Data Model & UML | System topology, PostgreSQL DDL, explicit FK indexes, 5 UML views, ADRs | `docs/ARCHITECTURE.md`, `docs/adr/` |
| `04` Backend Resilience & Seams | Deep module seams, transactional outbox, atomic counters, client deadlines | Domain services and DTO boundaries |
| `05` Frontend Craft & State Integrity | Parallel loaders, `AbortController` guards, submit locks, reduced motion, `390px` floor | Accessible routes and form states |
| `06` Security, Tenant Isolation & AppSec | `Argon2id` auth, CSP/CORS, `FORCE RLS`, SSRF IP pinning, masked logs | Auth middleware, RLS SQL, `.env.example` |
| `07` Observability, Testing & CI/CD | Regex-sanitized `traceId` logs, funnel telemetry, seam TDD, Playwright + CI checks | Logger, test suite, `.github/workflows/` |
| `08` Infrastructure, Deployment & Living Docs | HTTPS reverse proxy, `SIGTERM` drain, expand-contract rollouts, `AGENTS.md` | `docs/DEPLOYMENT.md`, `AGENTS.md` |

## How lz-prototype-canvas Works

When building a user-facing product or redesigning every view before coding, `lz-prototype-canvas` drives a structured `1`-question-per-turn discovery interview, establishes calibrated OKLCH tokens and reusable primitives before drawing screens, checks spatial layout and accessibility floors via `validate_canvas_manifest.py`, and renders every desktop, mobile (`390x844`), loading, empty, and error route onto an infinite canvas using your active MCP adapter (`FigCraft`, `Figma MCP`, `Doop MCP`, or standalone `file://` preview).

```mermaid
flowchart LR
    DETECT["0. Detect Stack & MCP"] --> ASK["1. Prototype Interview"]
    ASK --> EXPLORE["2. Variant Harness"]
    EXPLORE --> TOKENS["3. OKLCH Design System"]
    TOKENS --> MAP["4. Spatial Canvas + MCP Sync"]
    MAP --> STRESS["5. Break-UI & Zero-CLS Audit"]

    style DETECT fill:#09090B,stroke:#F2F4F6,color:#F2F4F6
    style MAP fill:#141517,stroke:#EB5A36,color:#F2F4F6
    style STRESS fill:#1C1D21,stroke:#F2F4F6,color:#F2F4F6
```

## Decision Board and Zero-Server CLI

Opening HTML pages that call `fetch()` over `file://` triggers browser CORS failures. Instead of launching a local HTTP server, both skills run zero-dependency Python 3 validators that validate JSON payloads against their schemas and emit standalone `file://` HTML bundles:

```bash
# Decision Selector HTML bundle
python3 skills/lz-software-factory-lite/scripts/validate_decision_json.py \
  skills/lz-software-factory-lite/assets/decision-data.example.json \
  --out /tmp/decision-index.html

# Infinite Canvas Spatial Map HTML bundle
python3 skills/lz-prototype-canvas/scripts/validate_canvas_manifest.py \
  skills/lz-prototype-canvas/assets/canvas-manifest.example.json \
  --out /tmp/canvas-preview.html
```

## Verification

Every commit runs CI checks in [validate.yml](./.github/workflows/validate.yml) validating frontmatter metadata, relative paths, JSON Schema compliance, unit tests across all skills, static HTML assembly, dash-free prose rules, and headless browser E2E checks:

```bash
python3 -m unittest discover -s skills/lz-software-factory-lite/scripts -p "test_*.py" -v
python3 -m unittest discover -s skills/lz-prototype-canvas/scripts -p "test_*.py" -v
python3 scripts/validate_repo.py
```

## Contributing

1. Fork this repository and create your folder under `skills/<kebab-case-name>/`.
2. Follow the frontmatter and standalone link rules in [AGENTS.md](./AGENTS.md).
3. Run both `unittest` discovery suites and `python3 scripts/validate_repo.py` before opening a pull request.

## License

MIT License. See [LICENSE](./LICENSE).
