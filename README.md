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

[Installation](#installation) | [Available Skills](#available-skills) | [How lz-software-factory-lite Works](#how-lz-software-factory-lite-works) | [Decision Board CLI](#decision-board-and-zero-server-cli) | [Contributing](#contributing)

</div>

---

## What this repository provides

Prompt-first coding tools skip product boundaries, database indexing, tenant isolation, and monitoring until bugs force rewrites. `lz-skills` packages reusable skills following the open [Agent Skills specification](https://agentskills.io/specification) so your coding agent applies structured discovery, live documentation verification, and concrete output contracts before writing boilerplate.

<p align="center">
  <img src="./.github/assets/decision-board-preview.png" alt="Interactive HTML Decision Selector preview showing two-step stack and library selection" width="880" />
</p>

## Installation

Install all skills or pull a single skill via `skills.sh`:

```bash
npx skills add lutfi-zain/lz-skills
```

Install `lz-software-factory-lite` directly:

```bash
npx skills add lutfi-zain/lz-skills --skill lz-software-factory-lite
```

Invoke inside your coding agent after installation:

```text
/lz-software-factory-lite
```

## Available Skills

| Skill | Purpose | Entry | Reference Docs |
|---|---|---|---|
| [**lz-software-factory-lite**](./skills/lz-software-factory-lite/README.md) | 8-pillar greenfield planner and build guide with non-linear entry, live docs lookup, standalone `file://` Decision Boards, schema validator, and ADRs | `/lz-software-factory-lite` | [SKILL.md](./skills/lz-software-factory-lite/SKILL.md) |

## How lz-software-factory-lite Works

Most builders already know part of their stack before opening a new repo. Instead of forcing a rigid linear wizard, the skill inspects your existing workspace first, marks completed layers as locked, and routes into open gaps across 8 pillars.

```mermaid
flowchart TD
    START(["/lz-software-factory-lite"]) --> SCAN["Step 0: Scan Workspace & Build 8-Pillar Gap Matrix"]
    SCAN --> INTERVIEW["Step 1: Frontier Clarification Interview"]
    INTERVIEW --> DOCS["Step 2: Live Official Docs Verification"]
    DOCS --> BOARD["Step 3: Validate JSON & Open file:// Decision Board"]
    BOARD --> ADR["Record Approved Choices & ADRs"]
    ADR --> SLICE["Step 4: Vertical-Slice Build (Pillars 04-08)"]
    SLICE --> VERIFY["Tests, Mobile 390px Check & Living Docs Sync"]

    style START fill:#09090B,stroke:#EB5A36,color:#F2F4F6
    style BOARD fill:#141517,stroke:#EB5A36,color:#F2F4F6
    style VERIFY fill:#1C1D21,stroke:#F2F4F6,color:#F2F4F6
```

1. Open `docs/` to see what already exists, then inspect every pillar cleanly:

| Pillar | What gets decided and built | Main outputs |
|---|---|---|
| 01. PRD and IA | Primary problem, roles, MVP cut line, entities, routes, visible navigation | `docs/PRD.md`, `docs/IA.md`, `GLOSSARY.md` |
| 02. Design system | OKLCH contrast tokens, 5-step type scale, tabular numerals, component boundaries | `DESIGN.md` |
| 03. Architecture and data | System topology, PostgreSQL DDL, explicit FK indexes, UML diagrams, trade-off records | `docs/ARCHITECTURE.md`, `docs/adr/` |
| 04. Backend resilience | Clean module seams, zero network calls inside DB transactions, atomic counters, timeouts | Domain services and DTO boundaries |
| 05. Frontend craft | Parallel loaders, render-time derived state, reduced motion, 390px touch targets | Accessible components and error states |
| 06. Security and isolation | Tenant query scoping, PostgreSQL `FORCE ROW LEVEL SECURITY`, SSRF blocking, masked logs | Auth middleware, RLS policies, `.env.example` |
| 07. Testing and CI | Structured JSON logs separated from funnel analytics, seam tests, CI workflows | Logger, test suite, `.github/workflows/` |
| 08. Deploy and docs | HTTPS reverse proxy or container config, expand-contract rollouts, `AGENTS.md` | `docs/DEPLOYMENT.md`, `AGENTS.md` |

## Decision Board and Zero-Server CLI

Opening HTML files that call `fetch()` over `file://` triggers browser CORS errors. Rather than asking you to launch a local web server, the skill ships a zero-dependency Python 3 validator (`validate_decision_json.py`) that validates your JSON configuration against the contract and writes a self-contained `index.html`:

```bash
python3 skills/lz-software-factory-lite/scripts/validate_decision_json.py \
  skills/lz-software-factory-lite/assets/decision-data.example.json \
  --out /tmp/decision-index.html
```

Open `/tmp/decision-index.html` directly in any browser, inspect trade-off tooltips and official doc links, pick a primary option in Step 1, toggle compatible libraries in Step 2, copy the generated prompt, and paste `[FACTORY_DECISION]` back into your agent session.

## Verification

Every skill commit runs CI validation in [validate.yml](./.github/workflows/validate.yml) checking frontmatter metadata, single-level file links, dash-free prose rules, static HTML assembly, and Python validator unit tests:

```bash
python3 -m unittest discover -s skills/lz-software-factory-lite/scripts -p "test_*.py" -v
```

## Contributing

1. Fork this repository and create your folder under `skills/<kebab-case-name>/`.
2. Follow the frontmatter and single-depth reference rules in [AGENTS.md](./AGENTS.md).
3. Run the local validator checks cleanly and open a pull request.

## License

MIT License. See [LICENSE](./LICENSE).
