# Pillar 06: Security, Tenant Isolation & AppSec Baseline

Embed application security controls during architecture and schema setup rather than bolting on patches before launch. Enforce defaults grounded in OWASP Top 10 and OWASP ASVS.

## 1. Access Control & Multi-Tenant / Owner Isolation

- **Prevent IDOR on Every Endpoint:** Never query records strictly by request `id` (`SELECT * FROM invoices WHERE id = $1`). Scope every authenticated read, update, and delete by the verified session tenant/owner (`WHERE id = $1 AND organization_id = $2`), returning `404` or `403` cleanly on mismatch.
- **PostgreSQL `FORCE ROW LEVEL SECURITY`:** For tenant-scoped tables in PostgreSQL, enable RLS (`ALTER TABLE ... ENABLE ROW LEVEL SECURITY; ALTER TABLE ... FORCE ROW LEVEL SECURITY;`) and bind policies strictly to session context variables set inside transaction wrappers (`SET LOCAL app.organization_id = ...`).
- **Restricted Public Capability Links:** When public read-only links exist without login (e.g. `/i/:public_token`), generate tokens with `>= 24-32` characters (`>= 128` bits cryptographic entropy via CSPRNG). Expose public lookups exclusively via scoped server functions/RPCs (`SECURITY DEFINER` returning curated fields only), never by granting `anon` direct table `SELECT`.
- **Verify Role Gates Server-Side:** UI hiding never secures actions. Enforce authentication and role checks inside middleware/handlers, including form actions and webhook/export routes.

## 2. Injection, Mass Assignment & SSRF Defense

1. **Strict Parameterization:** Use bound parameters (`$1`, `?`, or typed ORM query builders) across every query. Never interpolate user input strings into SQL, shell commands, or template fragments.
2. **Schema Allowlisting (Anti-Mass Assignment):** Validate request payloads through explicit schema parsers (Zod/Pydantic) and pass allowlisted fields into persistence writes rather than spreading `...req.body` directly into inserts or updates.
3. **SSRF Protection on Outbound URLs:** Whenever the backend fetches user-provided URLs (webhooks, link previews, asset fetchers), restrict protocols strictly to `https://` (`http://` dev-only), resolve DNS hostnames, and block RFC-1918 private networks, loopback (`127.0.0.0/8`), and cloud metadata IPs (`169.254.169.254`).
4. **XSS-Safe Rendering:** Escape dynamic strings cleanly (`textContent`, framework safe JSX bindings, explicit escaping helpers) rather than writing raw HTML or calling `eval` on untrusted strings.

## 3. Secrets, Logging Hygiene & Edge Limits

- **Secrets Outside Git & Bundles:** Keep keys, tokens, and DSNs in environment variables excluded from client bundles and committed code. Ship `.env.example` documenting placeholder variable names only, and validate required env keys cleanly on server startup.
- **PII Redaction in Logs:** Mask emails (`m***@domain.com`), tokens, passwords, and payment secrets before passing payloads to structured loggers. Never dump raw `req.headers` (Authorization/Cookie) or full `req.body` blindly in error handlers.
- **Rate Limiting & Edge Guardrails:** Throttle authentication attempts, password resets, and high-entropy public token routes cleanly (`HTTP 429` + `Retry-After`) at API middleware or edge proxy layers.
- **Web Baseline Hygiene:** Enforce `HTTPS` across all asset loads (zero mixed content), add `rel="noopener noreferrer"` on external `target="_blank"` anchors, and pin any external CDN dependency scripts with Subresource Integrity (`integrity="..."`).
