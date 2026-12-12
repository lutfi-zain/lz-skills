# Pillar 08: Infrastructure, Deployment, Rollback & Living Docs

Ship the greenfield app safely with reproducible runtime packaging, encrypted DNS/TLS termination, reversible database releases, graceful process shutdown, and concise repository instructions synced with shipped reality.

## 1. Deployment Topology, Runtime Signals & TLS Baseline

Select an infrastructure path aligned with Pillar 03 complexity:
- **Containerized VPS / Cloud VM (`Docker Compose` + Reverse Proxy + `HTTPS` Edge/Cloudflare):** Pin exact base image digests/versions, configure non-root container users, isolate PostgreSQL on private Docker networks, terminate TLS at the edge/proxy, and explicitly pin trusted reverse-proxy IPs (`trust proxy`) so client `X-Forwarded-For` headers cannot be spoofed to bypass rate limiters or audit IP logging.
- **Managed PaaS (`Fly.io` / `Render` / `Railway` / Edge Functions):** Lock build commands, start commands, separate `/health` (liveness) and `/ready` (DB readiness) checks, environment secret syncing, and zero-downtime rollout health gates.
- **Graceful `SIGTERM` Drain:** Intercept `SIGTERM` on app startup: stop accepting new connections immediately, mark readiness failing, wait for in-flight HTTP requests and active queue workers to drain within a bounded grace period, and close database pools deterministically.

Document exact provisioning steps in `docs/DEPLOYMENT.md` covering environment variables (names only, pointing to `.env.example`), automated daily DB backup retention (`pg_dump` encrypted offsite + WAL archiving / PITR where supported), **periodic restore drills** verified on a staging instance before launch, and post-rollout health checks.

## 2. Safe Rollout & Rollback Checklists

- **Expand-Contract Database Changes:** When evolving live tables, deploy backward-compatible additive migrations (`Expand`), release application code writing both old and new shapes, migrate existing rows in bounded batches, and remove retired columns (`Contract`) in a later release so code rollbacks never fail against missing columns.
- **Rollback Runbook:** Record exact rollback commands (previous container image digest or git release tag) alongside database point-in-time recovery / snapshot restore commands so recovery finishes in minutes under incident pressure.

## 3. Living Documentation & Project `AGENTS.md`

Finish every greenfield milestone by aligning documentation with verified reality:
1. **Sync Specs & ADRs:** Move completed work notes out of temporary drafts, ensure every shipped endpoint/table matches `docs/ARCHITECTURE.md` and `GLOSSARY.md`, and verify accepted ADRs in `docs/adr/` reflect actual code seams.
2. **Generate Compact `AGENTS.md`:** Capture only knowledge an agent cannot infer by reading `package.json`: exact verified test/build commands, canonical domain entities from `GLOSSARY.md`, `2-3` canonical reference files demonstrating preferred module structure, and non-negotiable security/data invariants.
3. **Human-Readable Docs Audit:** Strip inflated marketing adjectives, filler openings, unverified numbers, and em/en-dashes from `README.md` and guides; confirm every code snippet and CLI flag matches current repository source.

## Completion Criteria

- [ ] `docs/DEPLOYMENT.md` records pinned topology, trusted reverse proxy IP config, `SIGTERM` drain behavior, env var names only, encrypted offsite backup + PITR restore drill, and step-by-step rollback commands.
- [ ] Every schema evolution follows Expand-Contract ordering so rolling back application binaries does not break live queries.
- [ ] `docs/ARCHITECTURE.md`, `GLOSSARY.md`, `docs/adr/`, `README.md`, and `AGENTS.md` match current tested commands, schemas, and canonical reference files.
