# Pillar 03: System Architecture, Data Model & UML

Design explicit system boundaries, physical storage rules, behavioral UML models, and reversible seams before scaffolding implementation files. Use live docs research plus the interactive Decision Board when stack choices remain open.

## 1. Topology Selection Heuristics

| Stack Pattern | Best Fit Scenario | When to Defer |
|---|---|---|
| **Modular Monolith (Single Runtime)** | Fast CRUD + SSR/forms + low operational headcount | Need isolated independent deploy cadence per domain |
| **Separated SPA + Typed REST/RPC API** | Interactive workspace UI + distinct external API consumers or workers | Public pages strictly require initial HTML SSR/SEO |
| **Full-Stack Meta-Framework (RSC / SSR Actions)** | Consolidated marketing + dynamic SEO pages + web dashboard in one repo | Heavy background compute, streaming engines, or separate mobile clients |

Select the simplest topology satisfying `docs/PRD.md` scale and latency goals. Do not split microservices prematurely unless distinct scaling, isolation, or team ownership boundaries genuinely demand separate deployments.

## 2. Relational Database & Schema Design Rules

When choosing PostgreSQL (or relational SQL stores):
1. **Money & Precision:** Store currency amounts either in integer minor units (`bigint` cents or integer base units matching the product's ISO-4217 currency) or exact fixed `numeric(18, 2)` when sub-unit tax/discount math is required. Document JS `Number.MAX_SAFE_INTEGER` boundaries and return formatted strings or serialized bigints across JSON APIs whenever minor units can exceed `2^53 - 1`. Never use binary floating-point (`float8`/`double`).
2. **Timestamps:** Store temporal events in `timestamptz` (UTC) and convert to user timezone only at display/format edges. Lock immutable issued document timestamps once published rather than calling dynamic `NOW()` at render time.
3. **Explicit Foreign Key Indexes:** PostgreSQL and SQL Server do **not** automatically index foreign-key columns. Add explicit `CREATE INDEX idx_<table>_<fk_col> ON <table>(<fk_col>)` on every foreign key (using `CREATE INDEX CONCURRENTLY` outside transactions when adding indexes to live populated tables).
4. **Migration Lock Safety:** Prefix schema changes with explicit `SET lock_timeout = '2s';` so stalled transactions fail fast instead of queueing table locks across active traffic. Batch large backfills or purges in bounded chunks (`LIMIT 1000`) instead of single unbounded transactions.
5. **SARGable Filtering:** Design columns and queries so `WHERE` predicates operate on bare indexed columns (range checks `>= start AND < end`) instead of wrapping columns in functions like `LOWER(email)` or `DATE(created_at)` without matching expression indexes.
6. **Constraint Enforcement:** Enforce invariants at the DB layer (`CHECK`, `UNIQUE`, `NOT NULL`, `ON DELETE RESTRICT` vs `CASCADE`) as defense-in-depth alongside application validation.

## 3. Mandatory Behavioral & Structural Diagrams (`docs/ARCHITECTURE.md`)

Represent the system in Mermaid (or vector design boards) covering five architectural views:
1. **System Context / Topology (`flowchart`):** Show explicit transport boundaries (`Browser -> Edge Proxy/TLS -> API -> PostgreSQL`) with real HTTP/RPC routes labeled on cross-boundary edges.
2. **Use Case Boundary:** Human roles, external/system actors, core capabilities, `<<include>>` / `<<extend>>` paths.
3. **Activity Swimlanes:** End-to-end operational flow separating User Actions, Application Validation/Math, and Persistence/External Calls.
4. **Sequence Critical Paths:** Exact lifeline timing for core mutations (atomic numbering locks, multi-step writes, public token lookups).
5. **State Machine Lifecycle:** Persistent states (`DRAFT`, active, partial, terminal states) and strict transition guards (`draft -> issued` vs invalid reverse jumps).

## 4. Architecture Decision Records (`docs/adr/`)

Do not bloat the repository with ceremony ADRs for trivial libraries. Create an ADR using `<SKILL_DIR>/assets/adr-template.md` **only when all three conditions hold**:
1. **Hard to reverse:** Changing this choice later carries high migration or rewrite cost (database engine, auth model, tenant isolation mechanism, money representation, primary framework).
2. **Surprising without context:** A future engineer reading the code would ask *"why was it built this way?"*.
3. **Result of a real trade-off:** Viable alternatives existed and one was selected for concrete project constraints.

## Completion Criteria

- [ ] `docs/ARCHITECTURE.md` captures topology boundaries, physical SQL DDL (explicit FK indexes, exact currency precision, `timestamptz`, `lock_timeout`), API/DTO endpoints, and all `5` architectural/UML views.
- [ ] Every hard-to-reverse, non-obvious trade-off meets the 3-part filter and is recorded in `docs/adr/000N-<slug>.md`.
- [ ] Schema DDL and route contracts align identically with `docs/PRD.md`, `docs/IA.md`, and `GLOSSARY.md`.
