# Pillar 04: Core Backend, Clean Seams & Resilience

Design backend modules for **leverage** and **testability**. Push complex domain rules behind compact public interfaces at explicit architectural seams instead of scattering logic across route handlers and pass-through service wrappers.

## 1. Deep Modules & Seam Discipline

- **Deep vs Shallow Modules:** Hide non-trivial orchestration, validation, and calculation logic inside well-bounded modules exposing minimal methods and clean parameters. Avoid thin pass-through wrappers where callers still manage multiple internal collaborators manually.
- **Explicit Dependency Injection:** Accept external adapters (clock, database repository, payment gateway, HTTP client) as parameters or constructor interfaces rather than instantiating concrete clients inside domain functions.
- **Pure Domain Logic Separated from Side Effects:** Keep tax/pricing arithmetic, state guard evaluation, and URL builders pure (inputs -> deterministic outputs) so unit tests exercise edge cases without database fixtures.
- **Boundary DTO Projections:** Never serialize raw ORM entities directly into HTTP responses. Map persistence records to explicit response DTOs so internal flags, tokens, and PII columns never leak accidentally.
- **Value Objects for Validated Primitives:** Wrap recurring formatted domain strings (money amounts, normalized E.164 phone numbers, sequential codes) in validated domain types or central parser schemas rather than repeating regex checks in every controller.
- **Hypothetical Seam Guard:** Introduce an interface abstraction only when variation or test isolation genuinely crosses that seam (real adapter + in-memory fake/stub). Skip speculative multi-layer abstractions over simple one-to-one queries.

## 2. Database Transaction & Concurrency Hygiene

1. **Zero Network I/O Inside DB Transactions:** Never call third-party HTTP/gRPC endpoints (payment gateways, email APIs, PDF webhooks) while holding an open database transaction or row lock. Persist local state first, perform external calls outside the transaction, then record results in a short follow-up transaction.
2. **Atomic Concurrency Control:** Replace in-memory `read -> compute -> save` sequences on balances, inventory, or counters with atomic SQL mutations (`UPDATE ... SET seq = seq + 1 RETURNING seq`) or optimistic version checks (`WHERE id = $1 AND version = $2`).
3. **Batch Lookups Against N+1 & $O(N^2)$ Loops:** Join or preload child rows cleanly instead of firing per-row queries inside loops. Index in-memory lookup arrays into `Map` or `Set` (`O(N + M)`) before cross-matching collections on hot paths.

## 3. Network Resilience & Memory Safety

- **Explicit Client Deadlines:** Configure explicit connect and request timeouts on every outbound HTTP client (`AbortSignal.timeout()` / framework timeout options). Default infinite waits cause cascading thread and connection-pool exhaustion.
- **Exponential Backoff with Full Jitter:** When retrying idempotent outbound operations, apply bounded exponential backoff multiplied by randomized jitter to prevent thundering-herd spikes on recovering downstreams.
- **Idempotency Keys on Financial/Mutation Flows:** Protect client retry-prone mutations (payment recording, webhook ingestion, invoice issuance) with unique idempotency keys or database unique constraints.
- **Stream Large Payloads:** Stream CSV/PDF exports and file uploads cleanly rather than buffering multi-megabyte binary responses entirely in heap RAM (`be-memory-oom-buffer` prevention).
- **Avoid God Classes & Circular Imports:** Split mixed responsibilities (calculation, PDF rendering, notification formatting, repository access) into cohesive single-purpose modules communicating via clean data structures or domain events.
