# Live Official Docs Research & Comparison Protocol

Never rely solely on memorized defaults when presenting frameworks, SDKs, or cloud runtimes in greenfield projects. Package ecosystems ship breaking API shifts frequently (for example React Server Components boundaries, PostgreSQL defaults, Tailwind `@theme` v4 syntax, or framework router changes).

## 1. Mandatory Verification & Offline Fallback

Before finalizing options in prose or generating `.factory/decisions/<pillar>.decision-data.json`:
1. **Query Official Primary Sources:** Search current official documentation pages, release changelogs, or package registry specs for every candidate stack/library you plan to list.
2. **Verify Cross-Pillar Compatibility:** Confirm each suggested UI library, schema validator, ORM, auth strategy, and runtime works coherently with pillars already marked `[LOCKED]` in Step 0.
3. **Record Verified URLs Only:** Populate every `docs[].url` field inside Decision Board JSON exclusively with canonical `https://` URLs verified during live research (or canonical repository/homepage URLs read directly from verified repository lockfiles/manifests).
4. **Offline / Airgapped Fallback:** When web lookup is disabled or blocked in the active session, do **not** fabricate deep documentation paths from memory. Disclose the offline gap explicitly to the user, mark unverified version/default notes clearly in prose (`docs/PRD.md` / Decision Board subtitle), and fall back to verified local repository manifests or concise terminal comparisons if safe canonical doc links are unavailable.

## 2. Comparative Evaluation Matrix Rubric

Grade candidates consistently against concrete project constraints rather than generic hype:

| Dimension | Question to Verify |
|---|---|
| **PRD Scope Fit** | Does this option minimize boilerplate for the locked MVP feature cut line? |
| **Operational Complexity** | Can the owner deploy, monitor, debug JSON logs, and run Expand-Contract migrations without unexpected multi-service overhead? |
| **AI Maintainability** | Does the tool expose deterministic schemas, strict typed interfaces, and explicit module seams where tests catch regressions quickly? |
| **Security Posture** | Does the default setup enforce parameterized queries, CSRF/origin validation, and tenant/owner isolation? |
| **Upgrade Stability** | Is the documented major version stable and actively maintained with direct migration guides? |

## 3. Beginner-Friendly Communication Standards

When educating less-experienced builders or presenting Decision Board summaries:
- Explain **what** each architectural mechanism solves in everyday language before comparing libraries (for example explain why SQL migrations need `SET lock_timeout` and explicit foreign-key indexes rather than assuming prior DBA background).
- Pair every "Recommended" flag with concrete PRD justification (*why it matches this specific product and team size*) plus balanced trade-offs (*when an alternative beats it*).
