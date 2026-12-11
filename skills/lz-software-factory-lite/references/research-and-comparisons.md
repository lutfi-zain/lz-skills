# Live Official Docs Research & Comparison Protocol

Never rely solely on memorized defaults when presenting frameworks, SDKs, or cloud runtimes in greenfield projects. Package ecosystems ship breaking API shifts frequently (for instance React Server Components boundaries, PostgreSQL version defaults, Tailwind `@theme` v4 configuration, or framework router changes).

## 1. Mandatory Live Verification Steps

Before finalizing options in prose or generating `<pillar>.decision-data.json`:
1. **Query Official Primary Sources:** Inspect current official documentation pages, release changelogs, or package registry specs for every candidate stack/library you plan to list.
2. **Verify Cross-Pillar Compatibility:** Confirm the suggested UI library, validator, ORM, auth strategy, and runtime fit cleanly with pillars already marked `[LOCKED]` in Step 0.
3. **Record Real URLs Only:** Populate every `docs[].url` field in Decision Board JSON exclusively with verified canonical documentation links retrieved during research. If live web lookup is offline or blocked, disclose which versions are drawn from verified repository configs versus unverified assumptions.

## 2. Comparative Evaluation Matrix Rubric

Grade candidates consistently against concrete project needs rather than generic hype:

| Dimension | Question to Verify |
|---|---|
| **PRD Scope Fit** | Does this option minimize boilerplate for the locked MVP feature cut line? |
| **Operational Complexity** | Can the owner deploy, monitor, debug logs, and run migrations without unexpected vendor lock-in or multi-service overhead? |
| **AI Maintainability** | Does the tool expose deterministic schemas, strict TypeScript/typed interfaces, and clear module seams where tests catch regressions quickly? |
| **Security Posture** | Does the default setup enforce parameterized queries, CSRF/origin validation, and clean session/tenant isolation? |
| **Upgrade Stability** | Is the documented major version currently stable and actively maintained with clear migration guides? |

## 3. Beginner-Friendly Communication Standards

When educating less-experienced builders or presenting Decision Board summaries:
- Explain **what** each architectural term does in plain language before comparing features (for example explain why an ORM + SQL migration tool needs explicit `lock_timeout` and FK indexes instead of assuming prior DBA training).
- Pair every "Recommended" flag with concrete PRD justification (*why it matches this specific product and team size*) plus honest trade-offs (*when another option beats it*).
