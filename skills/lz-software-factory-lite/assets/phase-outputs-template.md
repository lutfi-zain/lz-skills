# Deliverable Manifest Template (Greenfield Software Factory)

Copy or instantiate relevant sections into `./docs/` as each pillar finishes. Leave unused sections out until that pillar starts.

## Pillar 01: PRD & Information Architecture (`docs/PRD.md`, `docs/IA.md`, `GLOSSARY.md`)
- Problem statement, primary outcome, and single-sentence value proposition
- Target user personas, mental models, and role permissions matrix
- Feature boundary: explicit `In-Scope (MVP)` vs `Out-of-Scope (Deferred)` table
- Domain entities, fields/types/nullability, and relationships (`1:1`, `1:N`, `M:N`)
- Taxonomy & state rules (persistent states vs derived states)
- Underlying Sitemap / Routes vs Visible Navigation (`nav`, `tabs`, `filters`) + Content-to-Screen mapping
- `GLOSSARY.md` canonical domain vocabulary (implementation-free)

## Pillar 02: Design System & UI Contracts (`DESIGN.md`)
- Brand/surface palette in OKLCH + verified WCAG AA (`>= 4.5:1` / `>= 3:1`) Light & Dark surfaces
- 5-step typographic scale, font families, tabular numeral rule, and measure limits
- Elevation/surface tokens, concentric corner radii, and fixed `z-index` scale
- Core component specifications with `whenToUse` and `whenNotToUse`
- Touch/keyboard/motion invariants and worst-case data constraints (`0`, `1`, `100+` items)

## Pillar 03: System Architecture, Data & UML (`docs/ARCHITECTURE.md`, `docs/adr/*.md`)
- Topology diagram (Mermaid `flowchart`) with exact transport boundaries
- Physical SQL DDL (PK/FK/UK constraints, `bigint` money units, `timestamptz`, explicit FK indexes)
- Behavioral UML models (`Use Case`, `Activity`, `Sequence` critical paths, `State Machine`)
- API / endpoint contracts (method, path, request/response schemas, failure codes)
- Architecture Decision Records (`docs/adr/0001-*.md`) for hard-to-reverse trade-offs

## Pillars 04-08 Completion Artifacts
- Pillar 04: Pure domain seam modules + outbound timeout/retry policies (`src/`)
- Pillar 05: Vertical-slice UI implementation + verified desktop/mobile states
- Pillar 06: Auth gates, Row-Level Security policies / tenant scoping, PII redaction, `.env.example`
- Pillar 07: Structured JSON logger, product analytics event taxonomy, red-green seam tests, `.github/workflows/` CI
- Pillar 08: VPS/Cloud deploy & TLS DNS runbook, `AGENTS.md` project guardrails, verified smoke checks
