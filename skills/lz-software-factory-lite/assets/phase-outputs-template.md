# Deliverable Manifest & Skeleton Template (Greenfield Software Factory)

Instantiate relevant sections into `./docs/` (and repo root `GLOSSARY.md`, `DESIGN.md`, `AGENTS.md`) as each active pillar completes. Leave deferred pillars out until they start.

## Pillar 01: PRD & Information Architecture

### `docs/PRD.md` Skeleton
- `# Product Requirements Document: <Project Name>`
- `## 1. Core Problem, Primary Outcome & Value Proposition`
- `## 2. Personas, Environments & Role Access Matrix`
- `## 3. Feature Scope: In-Scope (MVP) vs Out-of-Scope (Deferred Phase 2)`
- `## 4. Business Rules & Worst-Case Edge Cases` (`0`, `1`, `100+` items, integer/numeric precision rules, duplicate/concurrency handling)
- `## 5. Non-Functional Targets & Acceptance Scenarios` (`390px` mobile viewport, latency, security posture)

### `docs/IA.md` Skeleton
- `# Information Architecture: <Project Name>`
- `## 1. Entities, Attributes & Relationships` (`1:1`, `1:N`, `M:N`, nullability, `RESTRICT` vs `CASCADE`)
- `## 2. State Taxonomy` (Persistent DB states vs derived query/UI states)
- `## 3. Sitemap & Route Tree` (Routes, auth boundary, visible entity fields per screen)
- `## 4. Visible Navigation & Primary CTAs` (Primary nav items, filter tabs, single dominant CTA per route)
- `## 5. External Touchpoints & Export Surfaces` (Mobile portal, deep links, downloadable documents)

### `GLOSSARY.md` Skeleton
- Canonical domain nouns, actor names, state names, and domain invariants (implementation-free)

## Pillar 02: Design System & UI Contracts (`DESIGN.md`)
- Brand/surface palette in OKLCH + computed WCAG AA contrast table (`>= 4.5:1` / `>= 3:1`) for Light & Dark themes
- 5-step typographic scale, font families, tabular numeral rule, and line measure bounds
- Elevation/surface tokens, concentric corner radii, `forced-colors` fallbacks, and fixed `z-index` scale
- Core component specifications (`whenToUse`, `whenNotToUse`, states: default, loading, empty, error)
- Touch (`>= 44px`, `>= 16px` editable input), keyboard, reduced-motion, and wrapping invariants

## Pillar 03: System Architecture, Data & UML (`docs/ARCHITECTURE.md`, `docs/adr/*.md`)
- `# System Architecture: <Project Name>`
- Topology diagram (Mermaid `flowchart`) with exact transport and proxy boundaries
- Physical SQL DDL (PK/FK/UK constraints, `bigint` minor units or fixed numeric money, `timestamptz`, explicit FK indexes, `lock_timeout`)
- Behavioral UML models (`Use Case`, `Activity` swimlanes, `Sequence` critical paths, `State Machine`)
- API / endpoint contracts (method, path, request/response DTO schemas, error codes)
- Architecture Decision Records (`docs/adr/0001-*.md`) only when all 3 ADR triggers apply

## Pillar 04: Backend Resilience & Seams (`src/`)
- Deep domain modules behind narrow public interfaces + boundary DTO mapping
- Atomic DB mutations / transactional outbox (zero network I/O inside DB transactions)
- Outbound HTTP timeouts, jittered backoff retries, scoped idempotency keys, streaming exports, body size caps

## Pillar 05: Frontend Craft & State Integrity (`src/`)
- Concurrent route loaders, `AbortController` cleanup, render-time derived state
- Double-submit guard with rollback, `401` draft retention, `> 400ms` matched-size skeletons
- Desktop (`1440x900`) and mobile (`390x844`, `scrollWidth <= innerWidth`) verified UI states

## Pillar 06: Security, Tenant Isolation & AppSec (`src/`, `supabase/` or migrations, `.env.example`)
- `Argon2id` password hashing, `HttpOnly`/`SameSite` cookies + CSRF guard, CORS allowlist
- Strict CSP (`script-src` nonce/hash, `frame-ancestors 'none'`) & browser security headers
- IDOR prevention + PostgreSQL `FORCE ROW LEVEL SECURITY` (`BYPASSRLS`-free runtime role, `SET LOCAL`, `NULLIF`)
- SSRF IPv4+IPv6 IP pinning + redirect disabled, upload magic-byte verification, webhook HMAC + replay window, masked logs, `.env.example`

## Pillar 07: Observability, Testing & CI/CD (`.github/workflows/`, `tests/`)
- Single-line structured JSON logger with regex-sanitized `requestId`/`traceId` + `/health` & `/ready` checks
- Separate domain funnel analytics stream
- Independent-oracle red-green seam tests, tenant RLS integration tests, real browser E2E checks
- CI checks: typecheck, lint, unit/RLS tests, production build, dependency & secret audit, Expand-Contract migration check

## Pillar 08: Infrastructure, Deployment & Living Docs (`docs/DEPLOYMENT.md`, `AGENTS.md`)
- `# Deployment & Operations Runbook: <Project Name>` (`docs/DEPLOYMENT.md`): topology, TLS termination, trusted proxy IP config, `SIGTERM` drain behavior, env var inventory (names only), daily backup + PITR restore drill procedure, step-by-step rollback commands
- Compact project `AGENTS.md`: verified test/build commands, canonical entities, 2-3 canonical reference files, and non-negotiable security invariants
