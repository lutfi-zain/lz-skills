---
name: lz-software-factory-lite
description: >
  End-to-end greenfield Software Factory workflow across 8 engineering pillars with
  non-linear gap-filling, live official documentation research, interactive file://
  HTML Decision Boards, and per-phase contract docs and ADRs. Use when planning or
  building a greenfield app, filling architectural gaps (PRD, IA, UX system,
  UML/ERD, backend, frontend, security, observability, CI/CD, deploy), or when the
  user says "/lz-software-factory-lite", "plan greenfield app", "8 pillars
  architecture", "PRD and information architecture", "interactive decision board",
  or "software factory lite".
license: MIT
metadata:
  author: lutfi-zain
  version: "1.0.0"
compatibility: "Designed for Antigravity, Claude Code, Codex, Pi, OpenCode, and any agent supporting the Agent Skills v1 specification. Uses Python 3.9+ stdlib for optional JSON validation and static file:// HTML assembly."
---

# LZ Software Factory Lite

A structured greenfield engineering workflow spanning 8 software production pillars. It detects decisions already made in your project, asks only about open trade-offs, verifies stack choices against live official documentation, presents interactive multi-step browser Decision Boards without starting a local server, and writes concrete architecture specs, ADRs, and verification tests alongside implementation.

## When to Use

- Starting a brand-new product or MVP and turning an idea into a production-ready architecture before writing boilerplate.
- Entering mid-stream with partial stack choices already fixed (for example React and PostgreSQL chosen) and filling missing pillars such as UI tokens, security isolation, observability, testing, or deployment.
- Defining complete PRD and Information Architecture boundaries (goals, user roles, MVP cut lines, sitemap vs navigation, entities, attributes, and ubiquitous glossary).
- Auditing whether a proposed app covers real engineering foundations beyond an initial prototype.

## Inputs

- **Project Goal & Context:** Problem statement, target user persona, constraints, or an existing repository path.
- **Target Language:** Match the user's conversation language (`en`, `id`, etc.) across all interview prompts, specs, ADRs, and Decision Board JSON (`lang` + `ui`).
- **Pre-Locked Decisions (Optional):** Any frameworks, databases, UI systems, auth models, or hosting targets already decided.

## Output Structure

Artifacts are written progressively into the active project repository as each pillar completes (templates live in `./assets/phase-outputs-template.md` and `./assets/adr-template.md`):

```text
docs/
├── PRD.md                      # Pillar 01: Goals, personas, MVP vs Phase 2 scope, edge cases
├── IA.md                       # Pillar 01: Sitemap/routes, navigation hierarchy, screen inventory
├── ARCHITECTURE.md             # Pillar 03: Topology, SQL DDL, UML/sequence models, API contracts
└── adr/
    └── 0001-<decision>.md      # Conditional hard-to-reverse trade-off records
GLOSSARY.md                     # Pillar 01: Canonical domain terms (no implementation leak)
DESIGN.md                       # Pillar 02: Perceptual OKLCH tokens, type scale, component rules
.factory/decisions/
├── <pillar>.decision-data.json # Validated Decision Board payload (user language)
└── index.html                  # Standalone file:// HTML generated when choices are needed
AGENTS.md                       # Pillar 08: Compact project rules, test commands, gold standards
```

## Process

### Step 0: Greenfield Gap Matrix (Non-Linear Entry)

Inspect existing workspace files (`package.json`, `pyproject.toml`, `docs/`, `DESIGN.md`, migrations, `.github/`) without guessing. Classify each of the 8 Pillars before asking the user any questions:

| Pillar | Focus Area | Discovery Signal | Detailed Reference |
|---|---|---|---|
| `01` PRD & IA | Scope, roles, sitemap, entities, glossary | `docs/PRD.md`, `docs/IA.md`, `GLOSSARY.md` | `./references/01-prd-and-information-architecture.md` |
| `02` Design & UI System | Perceptual tokens, components, prototype | `DESIGN.md`, token stylesheets, comps | `./references/02-design-system-and-ui-craft.md` |
| `03` Architecture & Data | Topology, SQL ERD, UML flows, API, ADRs | `docs/ARCHITECTURE.md`, schema DDL, `docs/adr/` | `./references/03-architecture-data-and-uml.md` |
| `04` Backend & Resilience | Clean seams, DB tx hygiene, timeouts, DTOs | API handlers, domain modules, clients | `./references/04-backend-resilience-and-seams.md` |
| `05` Frontend Craft | Async waterfalls, state split, motion, a11y | UI routes, forms, hooks, error/loading states | `./references/05-frontend-craft-and-state.md` |
| `06` Security & Isolation | Auth, IDOR/RLS, SSRF, PII redaction, CSP | Auth middleware, RLS policies, `.env.example` | `./references/06-security-isolation-and-appsec.md` |
| `07` Observability & CI | Structured JSON logs, funnel telemetry, TDD, CI | Logger, analytics events, tests, workflows | `./references/07-observability-testing-and-cicd.md` |
| `08` Deploy & Living Docs | VPS/cloud TLS deploy, rollback, `AGENTS.md` | Dockerfile/compose, deploy docs, `AGENTS.md` | `./references/08-deploy-ops-and-living-docs.md` |

Mark each pillar `[LOCKED]`, `[PARTIAL]`, or `[OPEN]`. Honor locked user decisions, confirm compatibility across pillars, and route directly to the highest-priority `[OPEN]` or `[PARTIAL]` pillar requested by the user.

### Step 1: Frontier Clarification Interview

Before proposing stacks or generating specs, map unresolved product, domain, and security questions into a dependency tree and interview the user cleanly:
- Ask only resolved-frontier questions (questions whose prerequisites are settled), giving a clear recommendation for each branch.
- Look up filesystem facts yourself; ask only human product/business decisions.
- Never invent features, metrics, or schema columns silently; lock ambiguities in `docs/PRD.md`, `docs/IA.md`, and `GLOSSARY.md` before designing code.

### Step 2: Live Official Docs Research

When a pillar involves choosing a framework, runtime, library, auth provider, database engine, or deployment platform:
1. Read `./references/research-and-comparisons.md` for comparison rubrics.
2. Search live official documentation (version compatibility, breaking changes, security defaults, runtime fit against locked pillars).
3. Record exact verified documentation URLs; exclude unverified URLs from outputs and Decision Boards.

### Step 3: Interactive `file://` Decision Board (Zero HTTP Server)

Whenever a pillar offers architectural or library choices (single primary architecture followed by compatible supporting libraries):
1. Read `./references/decision-board-contract.md` and inspect `./assets/decision-contract.schema.json`.
2. Author `<pillar>.decision-data.json` strictly in the user's active language (`lang` + complete `ui` keys), providing beginner-friendly explanations, PRD fit rationale, verified doc URLs, and heuristic trade-off sections (`positive` / `negative`).
3. Validate the JSON AND assemble a standalone HTML file using the zero-server Python CLI validator:

```bash
python3 ./scripts/validate_decision_json.py .factory/decisions/<pillar>.decision-data.json \
  --template ./assets/decision-board-fui.html \
  --out .factory/decisions/index.html
```

4. Direct the user to open `.factory/decisions/index.html` directly via `file://` in any browser, inspect details, select options across steps, click **Copy Prompt**, and paste `[FACTORY_DECISION]` back into the chat session.
5. After selections return, create ADRs in `docs/adr/` only when a decision meets the 3 ADR criteria in `./references/03-architecture-data-and-uml.md` using `./assets/adr-template.md`.

### Step 4: Vertical-Slice Build & Progressive Verification

Load only the pillar reference file required for the active build step (`04` through `08`). Deliver features as vertical slices rather than disconnected horizontal layers:
1. Agree on public test seams before writing tests, write a failing test against an independent worked expectation, implement minimal clean logic inside the seam, and reach green.
2. Verify UI renders at both desktop (`1440x900`) and constrained mobile (`390x844`) viewports with zero horizontal overflow, clean accessibility contrast/targets, and zero console errors.
3. Harden security boundaries, structured logs, product analytics hooks, CI workflows, and deployment checklists before marking the project ready.

## Critical Rules

- **Verify before recommending:** Search live official docs for current library/framework versions and features before emitting options or Decision Board JSON; state gaps honestly if lookup is unavailable.
- **Standalone zero-server Decision Boards:** Never start a background HTTP server just to preview Decision Boards; assemble `index.html` with `validate_decision_json.py --out` so `file://` opens without CORS errors.
- **Language parity:** Render every interface label (`ui` dictionary), option summary, tooltip, spec, and ADR in the user's language (`lang`).
- **No premature coding on planning turns:** Finish PRD, IA boundaries, core data model, and explicit user selections before scaffolding full feature code unless the user explicitly asks to execute a build step directly.
- **No fabricated specifics or typography slop:** Reject invented benchmarks, fake placeholder metrics, decorative AI fluff, em-dashes (`U+2014`), or en-dashes (`U+2013`) in documentation, specs, and Decision Board JSON (enforced by the validator).
- **Load references on demand:** Keep context lean by reading only the pillar reference (`./references/01-*.md` to `./references/08-*.md`) needed for the current active phase.

## References & Assets Index

- `./references/01-prd-and-information-architecture.md` - PRD scope gates, IA vs Sitemap separation, entities, `GLOSSARY.md`
- `./references/02-design-system-and-ui-craft.md` - `DESIGN.md`, OKLCH contrast, type scale, component contracts, anti-slop UI rules
- `./references/03-architecture-data-and-uml.md` - Topology choices, PostgreSQL physical DDL rules, UML diagrams, ADR trigger rules
- `./references/04-backend-resilience-and-seams.md` - Deep modules, seams, atomic DB transactions, outbound resilience, DTO boundaries
- `./references/05-frontend-craft-and-state.md` - Render/waterfall prevention, motion restraint, layout stability, mobile touch floors
- `./references/06-security-isolation-and-appsec.md` - OWASP ASVS controls, tenant RLS/IDOR prevention, SSRF guards, secret hygiene
- `./references/07-observability-testing-and-cicd.md` - JSON logging, funnel telemetry, red-green seam testing, pre-commit/CI checks
- `./references/08-deploy-ops-and-living-docs.md` - Hosting, TLS DNS, expand-contract migrations, living docs and `AGENTS.md`
- `./references/decision-board-contract.md` - Multi-step JSON payload guide and `validate_decision_json.py --out` usage
- `./references/research-and-comparisons.md` - Live docs verification protocol and stack trade-off heuristics
- `./assets/decision-board-fui.html` - Zero-dependency HUD/FUI interactive Decision Selector template
- `./assets/decision-contract.schema.json` - Formal JSON Schema (`1.0.0`) for Decision Selector configurations
- `./assets/decision-data.example.json` - Validated 2-step example configuration (`single` -> conditional `multiple`)
- `./assets/phase-outputs-template.md` - Deliverable artifact checklist across Pillars 01 to 08
- `./assets/adr-template.md` - Lightweight Architecture Decision Record template
- `./scripts/validate_decision_json.py` - Zero-dependency JSON contract validator and static `index.html` assembler
- `./scripts/test_validate_decision_json.py` - Automated unit test suite for validator contracts and HTML escaping
