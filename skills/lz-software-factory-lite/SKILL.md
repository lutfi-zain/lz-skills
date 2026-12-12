---
name: lz-software-factory-lite
description: >
  End-to-end greenfield Software Factory workflow across 8 engineering pillars with
  non-linear gap-filling, live official documentation research, interactive file://
  HTML Decision Boards, and per-phase contract docs and ADRs. Use when planning or
  building a greenfield app, drafting a PRD or information architecture, setting up a
  design system, authoring ARCHITECTURE.md or UML/ERD models, generating an
  interactive HTML decision board, auditing production foundations, or when the user
  says "/lz-software-factory-lite", "plan greenfield app", "8 pillars architecture",
  "PRD and information architecture", "interactive decision board", or "software
  factory lite".
license: MIT
metadata:
  author: lutfi-zain
  version: "1.0.0"
compatibility: "Designed for Antigravity, Claude Code, Codex, Pi, OpenCode, and any agent supporting the Agent Skills v1 specification. Uses Python 3.9+ stdlib for JSON validation and static file:// HTML assembly."
---

# LZ Software Factory Lite

A structured greenfield engineering workflow spanning 8 software production pillars. It inspects decisions already locked in your repository, clarifies only unresolved trade-offs, verifies candidate stacks against live official documentation, presents interactive multi-step browser Decision Boards without starting a local HTTP server, and produces concrete architecture specs, ADRs, and verification tests alongside vertical-slice implementation.

## When to Use

- Turning a new product concept or MVP into verified requirements, data models, UI tokens, and security boundaries before generating boilerplate.
- Entering mid-stream with existing stack commitments (for example React and PostgreSQL already chosen) and closing missing pillars such as design tokens, row-level tenant isolation, structured logging, tests, or deployment ops.
- Establishing clear PRD and Information Architecture boundaries (goals, roles, MVP cut lines, sitemap vs visible navigation, domain entities, and ubiquitous vocabulary).
- Reviewing whether an existing prototype meets production readiness across engineering, AppSec, observability, and deploy operations.

## Inputs

- **Project Goal & Context:** Problem statement, target user personas, operational constraints, or an active repository path.
- **Target Language:** Match the user's conversation language (`en`, `id`, etc.) across all interview prompts, specs, ADRs, and Decision Board JSON (`lang` + `ui`).
- **Pre-Locked Decisions (Optional):** Any frameworks, databases, UI systems, auth mechanisms, or hosting providers already fixed.

## Output Structure

Write artifacts progressively into the active project repository as each pillar completes (skeleton templates live in `./assets/phase-outputs-template.md` and `./assets/adr-template.md`):

```text
docs/
├── PRD.md                      # Pillar 01: Goals, personas, MVP vs Phase 2 cut line, edge cases
├── IA.md                       # Pillar 01: Sitemap/routes, navigation hierarchy, screen mapping
├── ARCHITECTURE.md             # Pillar 03: Topology, SQL DDL, UML/sequence models, API contracts
├── DEPLOYMENT.md               # Pillar 08: Runtime packaging, TLS DNS, env vars, rollback steps
└── adr/
    └── 0001-<decision>.md      # Conditional hard-to-reverse trade-off records
GLOSSARY.md                     # Pillar 01: Canonical domain terms (implementation-free)
DESIGN.md                       # Pillar 02: Perceptual OKLCH tokens, type scale, component rules
.factory/decisions/
├── <pillar>.decision-data.json # Validated Decision Board payload (user language)
└── index.html                  # Standalone file:// HTML generated when choices are open
AGENTS.md                       # Pillar 08: Compact project rules, test commands, reference paths
```

## Process

Let `<SKILL_DIR>` be the directory containing this `SKILL.md` file whenever invoking scripts or reading assets from inside a target repository.

### Step 0: Greenfield Gap Matrix (Non-Linear Entry)

Inspect existing repository files (`package.json`, `pyproject.toml`, `docs/`, `DESIGN.md`, migrations, `.github/`) before asking questions. Classify all 8 Pillars:

| Pillar | Focus Area | Discovery Signal | Detailed Reference |
|---|---|---|---|
| `01` PRD & Information Architecture | Scope, roles, sitemap, entities, glossary | `docs/PRD.md`, `docs/IA.md`, `GLOSSARY.md` | `./references/01-prd-and-information-architecture.md` |
| `02` Design System & UI Craft | Perceptual tokens, type scale, components | `DESIGN.md`, token stylesheets, comps | `./references/02-design-system-and-ui-craft.md` |
| `03` System Architecture, Data Model & UML | Topology, SQL DDL, UML flows, API, ADRs | `docs/ARCHITECTURE.md`, schema DDL, `docs/adr/` | `./references/03-architecture-data-and-uml.md` |
| `04` Backend Resilience & Seams | Deep seams, DB tx hygiene, timeouts, DTOs | API handlers, domain modules, clients | `./references/04-backend-resilience-and-seams.md` |
| `05` Frontend Craft & State Integrity | Waterfalls, state split, motion, a11y | UI routes, forms, hooks, loading/error states | `./references/05-frontend-craft-and-state.md` |
| `06` Security, Tenant Isolation & AppSec | Auth, IDOR/RLS, SSRF, CSP, PII redaction | Auth middleware, RLS policies, `.env.example` | `./references/06-security-isolation-and-appsec.md` |
| `07` Observability, Testing & CI/CD | Structured JSON logs, funnel telemetry, TDD, CI | Logger, analytics events, tests, workflows | `./references/07-observability-testing-and-cicd.md` |
| `08` Infrastructure, Deployment & Living Docs | VPS/cloud TLS deploy, rollback, `AGENTS.md` | Dockerfile/compose, `docs/DEPLOYMENT.md`, `AGENTS.md` | `./references/08-deploy-ops-and-living-docs.md` |

Mark each pillar `[LOCKED]`, `[PARTIAL]`, or `[OPEN]`. Respect locked decisions, verify compatibility across pillars, and route directly to the highest-priority `[OPEN]` or `[PARTIAL]` pillar needed for the task.

### Step 1: Frontier Clarification Interview

Read `./references/01-prd-and-information-architecture.md` when Pillar 01 is open or partial. Map unresolved product, domain, and compliance questions into a dependency tree before proposing libraries:
- Ask only resolved-frontier questions whose prerequisites are settled, proposing a concrete recommendation for each branch.
- Read codebase and filesystem facts yourself; reserve questions strictly for human product, business, and risk decisions.
- Surface ambiguities explicitly rather than guessing features, metrics, or columns.

### Step 2: Live Official Docs Research

When any open pillar requires selecting frameworks, runtimes, libraries, auth mechanisms, databases, or hosting platforms:
1. Read `./references/research-and-comparisons.md` for evaluation criteria.
2. Search live official documentation (version compatibility, breaking changes, security defaults, fit with locked pillars).
3. Record exact verified documentation URLs. If web access is unavailable in the current environment, state that gap explicitly in prose and use only locally verified manifests/configs rather than guessing deep documentation URLs.

### Step 3: Interactive `file://` Decision Board (Zero HTTP Server)

Whenever an active pillar presents open architectural or library trade-offs (`single` primary choice chained into compatible supporting libraries or multi-criteria evaluation):
1. Read `./references/decision-board-contract.md` and inspect `./assets/decision-contract.schema.json`.
2. Author `.factory/decisions/<pillar>.decision-data.json` strictly in the user's language (`lang` + all required `ui` keys), including beginner explanations, PRD fit rationale, verified doc URLs, and heuristic trade-off sections (`positive` / `negative`).
3. Validate the JSON AND generate `.factory/decisions/index.html` using the zero-server Python CLI (it auto-locates `<SKILL_DIR>/assets/decision-board-fui.html` relative to the script):

```bash
python3 "<SKILL_DIR>/scripts/validate_decision_json.py" \
  .factory/decisions/<pillar>.decision-data.json \
  --out .factory/decisions/index.html
```

4. If the user has direct local filesystem browser access, share the clickable `file://` path to `.factory/decisions/index.html` so they can inspect options, lock selections across steps, click **Copy Prompt**, and paste `[FACTORY_DECISION]` back into chat. In headless/remote SSH sessions where local `file://` browser access is unavailable, offer the same choice matrix directly as compact Markdown options with official URLs so decisions stay unblocked.

### Step 4: Contract Specs & Conditional ADRs

Before generating application boilerplate for open pillars:
- Produce `docs/PRD.md`, `docs/IA.md`, and `GLOSSARY.md` following `./references/01-prd-and-information-architecture.md`.
- Produce `DESIGN.md` following `./references/02-design-system-and-ui-craft.md`.
- Produce `docs/ARCHITECTURE.md` following `./references/03-architecture-data-and-uml.md` and instantiate skeleton sections from `./assets/phase-outputs-template.md`.
- Create numbered ADRs under `docs/adr/` using `./assets/adr-template.md` only when a decision meets all 3 ADR triggers in `./references/03-architecture-data-and-uml.md`.

### Step 5: Vertical-Slice Build, Hardening & Living Docs

Load only the pillar reference file required for the active build step (`04` through `08`) and implement features as end-to-end vertical slices:
1. Define public module seams (`04`), write failing tests from independent worked expectations (`07`), implement minimal code inside the seam, and verify green.
2. Build accessible responsive views (`05`) verified at both desktop (`1440x900`) and mobile (`390x844`) with zero horizontal overflow, verified contrast, and zero console errors.
3. Enforce AppSec boundaries (`06`), telemetry + CI checks (`07`), deployment + expand-contract rollouts (`docs/DEPLOYMENT.md`), and concise repository rules (`AGENTS.md`) (`08`).

## Critical Rules

- **Verify before recommending:** Search live official docs for current library/framework behavior before proposing stacks or generating Decision Board JSON; disclose offline gaps plainly rather than guessing URLs or versions.
- **Standalone zero-server Decision Boards:** Never start a background HTTP server to preview a Decision Board; assemble `.factory/decisions/index.html` via `<SKILL_DIR>/scripts/validate_decision_json.py --out` so `file://` loads without CORS errors.
- **Language parity:** Match the user's conversation language (`lang`) across every `ui` label, card explanation, tooltip, spec, and ADR.
- **Spec contracts before implementation:** Lock open PRD, IA, data schema, and user stack selections before scaffolding full feature code unless the user explicitly directs skipping planning to execute a later pillar.
- **Evidence-grounded writing:** Include only verified metrics, authentic domain examples, and plain ASCII punctuation (zero em-dash `U+2014` or en-dash `U+2013`, enforced by the validator).
- **Load references on demand:** Read only the pillar reference (`./references/01-*.md` to `./references/08-*.md`) active for the current step.

## References & Assets Index

- `./references/01-prd-and-information-architecture.md` - PRD cut lines, Sitemap vs Navigation, entity dictionary, `GLOSSARY.md`
- `./references/02-design-system-and-ui-craft.md` - `DESIGN.md`, OKLCH contrast, type scale, component contracts, anti-slop gates
- `./references/03-architecture-data-and-uml.md` - Topology heuristics, PostgreSQL DDL rules, 5 UML views, ADR triggers
- `./references/04-backend-resilience-and-seams.md` - Deep modules, DB transactions, outbox, idempotency, DTOs
- `./references/05-frontend-craft-and-state.md` - Parallel loaders, state split, abort/lock safety, motion, `390px` touch floors
- `./references/06-security-isolation-and-appsec.md` - Auth/CSRF/CSP, tenant IDOR/RLS, SSRF IP pinning, upload & log hygiene
- `./references/07-observability-testing-and-cicd.md` - Request ID logs, funnel telemetry, red-green seam TDD, CI gates
- `./references/08-deploy-ops-and-living-docs.md` - TLS deploy, graceful drain, expand-contract rollouts, `docs/DEPLOYMENT.md`, `AGENTS.md`
- `./references/decision-board-contract.md` - Multi-step JSON payload guide and zero-server CLI usage
- `./references/research-and-comparisons.md` - Live docs verification protocol, offline fallback, comparison rubric
- `./assets/decision-board-fui.html` - Zero-dependency HUD/FUI interactive Decision Selector template
- `./assets/decision-contract.schema.json` - Formal JSON Schema (`1.0.0`) for Decision Selector configurations
- `./assets/decision-data.example.json` - Validated 2-step example configuration (`single` -> conditional `multiple`)
- `./assets/phase-outputs-template.md` - Deliverable skeleton sections across Pillars 01 to 08
- `./assets/adr-template.md` - Lightweight Architecture Decision Record template
- `./scripts/validate_decision_json.py` - Zero-dependency JSON contract validator and static `index.html` assembler
