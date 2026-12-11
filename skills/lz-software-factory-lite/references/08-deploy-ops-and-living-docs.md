# Pillar 08: Infrastructure, Deployment, Rollback & Living Docs

Ship the greenfield app safely with reproducible runtime packaging, encrypted DNS/TLS termination, reversible database releases, and concise repository instructions synced with shipped reality.

## 1. Deployment Topology & TLS Baseline

Select an infrastructure path aligned with Pillar 03 complexity:
- **Containerized VPS / Cloud VM (`Docker Compose` + Reverse Proxy + `HTTPS` Edge/Cloudflare):** Pin exact runtime base versions, declare healthchecks (`HEALTHCHECK`), configure non-root container users, isolate PostgreSQL on private Docker networks, and put automated TLS edge termination cleanly in front of application ports.
- **Managed PaaS (`Fly.io` / `Render` / `Railway` / Edge Functions):** Lock build commands, start commands, healthcheck path (`/health`), environment secret syncing, and zero-downtime readiness checks.

Document exact provisioning steps cleanly in `docs/DEPLOYMENT.md` covering environment variables (names only, pointing to `.env.example`), automated daily DB backup retention (`pg_dump` encrypted offsite), and health verification after rollout.

## 2. Safe Rollout & Rollback Checklists

- **Expand-Contract Database Changes:** When evolving live tables, deploy backward-compatible additive migrations (`Expand`), release code writing both/new shapes, and clean up retired columns (`Contract`) in a later release so code rollbacks never fail against missing columns.
- **Rollback Runbook:** Record one concrete rollback command path (previous container image digest or git release tag) alongside DB snapshot restore instructions so recovery takes minutes under stress.

## 3. Living Documentation & Project `AGENTS.md`

Finish every greenfield milestone by aligning documentation with verified reality:
1. **Sync Specs & ADRs:** Move completed work notes out of temporary drafts, ensure every shipped endpoint/table matches `docs/ARCHITECTURE.md` and `GLOSSARY.md`, and verify accepted ADRs in `docs/adr/` reflect actual code seams.
2. **Generate Compact `AGENTS.md`:** Capture only knowledge an agent cannot infer by reading `package.json`: exact verified test/build command, canonical domain entities from `GLOSSARY.md`, 2-3 "gold standard" reference files showing desired architecture patterns, and non-negotiable security/data invariants.
3. **Human-Readable Docs Audit:** Strip inflated marketing adjectives, filler openings, unverified numbers, and em/en-dashes from `README.md` and guides; confirm every code snippet and CLI flag matches current repository source cleanly.
