# Pillar 07: Observability, Product Analytics, Testing & CI/CD

Separate **how the system performs** (infrastructure observability) from **what users accomplish** (product analytics), verify core behavior through red-green seams, and block bad merges automatically in CI.

## 1. Two Distinct Telemetry Streams

| Concern | Purpose | Concrete Minimum Implementation |
|---|---|---|
| **Infrastructure Observability** | Diagnose latency spikes, failed renders, DB stalls, and uptime SLOs | Structured single-line JSON logs (`timestamp`, `level`, `traceId`, `route`, `status`, `durationMs`, `errCode`) with PII masked + `/health` & `/ready` checks verifying DB connectivity |
| **Product & Funnel Analytics** | Understand activation, drop-off steps, and customer engagement | Dedicated domain events (`invoice_published`, `payment_recorded`, `last_viewed_at` timestamp on public link open) separated from debug error logs |

- Sanitize incoming `X-Request-Id` / `traceId` headers against a strict allowlist regex (`^[A-Za-z0-9._-]{8,64}$`, replacing invalid or missing values with a freshly generated UUID) before propagating across HTTP, DB, and background job logs to prevent log injection.
- Add graceful error boundaries (frontend fallback UI with safe reload trigger; API structured JSON error envelopes without stack trace leaks in production).

## 2. Red-Green Seam Testing Strategy

Follow disciplined vertical-slice TDD:
1. **Agree on Public Seams First:** Identify public behavioral seams before writing tests (tax/money calculator, state machine guard, API route boundary, public link token check). Do not couple tests to private helper internals or CSS class noise.
2. **Test One Vertical Slice at a Time:** Avoid bulk horizontal test generation against imagined APIs. Follow `failing test -> minimal implementation -> green`, advancing one slice per iteration.
3. **Never Write Tautological Assertions:** Derive expected values from independent worked hand-calculations or written PRD specs (`assert calculateTax(1000000) == 110000`) rather than reproducing production arithmetic inside the test body.
4. **Mock Only External Boundaries:** Use in-memory fakes/stubs at external edges (third-party HTTP clients, mailers, clock) rather than mocking internal domain collaborators.

## 3. End-to-End Browser Verification

Verify rendered features on real headless Chromium against live state rather than guessing from markup alone:
- Zero uncaught `pageerror` exceptions and zero failed network or console error logs.
- Complete key journeys end-to-end (form submission validation error recovery -> valid publish -> list refresh -> public read-only view).
- Check desktop (`1440x900`), wide zoom-out (`2400x1500`), and mobile (`390x844`, `scrollWidth <= innerWidth`).

## 4. Automated Pre-Commit & CI Pipeline

Before launch, configure automated fast-fail gates in `.github/workflows/` (plus optional local pre-commit hooks):
- Static typecheck (`tsc --noEmit` / Python type check) and lint checks.
- Deterministic domain unit tests, schema validation suite, AND real PostgreSQL tenant-isolation (`FORCE RLS`) integration tests verifying cross-tenant queries return empty or `404`/`403`.
- Dependency vulnerability audit (`npm audit` / `pip-audit`) and secret-leak scan on tracked files.
- Production build check confirming zero broken imports or missing required config defaults.
- Migration dry-run check verifying `SET lock_timeout`, additive Expand-Contract forward safety (matching Pillar 08 rather than naive destructive down-migrations), and idempotent seed checks.

## Completion Criteria

- [ ] Structured JSON logging propagates regex-sanitized `traceId`, masks PII, and runs alongside `/health` + `/ready` checks and separated domain analytics events.
- [ ] Red-green unit tests cover critical domain seams with independent expected values, and live DB integration tests verify tenant isolation.
- [ ] Headless browser checks pass desktop (`1440x900`), wide, and mobile (`390x844`) journeys with zero runtime errors.
- [ ] CI enforces typecheck, lint, unit/RLS tests, build, dependency/secret scans, and Expand-Contract migration lock validation.
