# Node.js APIs
- Authenticate and authorize per request; validate schema and allowlist writable/returnable fields. Do not infer identity from request body.
- Use parameterized DB queries, rate limiting, secure password hashing and session expiry; never log Authorization headers, tokens, passwords or full bodies.
- Implement CORS allowlists, CSRF protection where relevant, and TLS. Treat webhooks as untrusted until signatures and replay protections are checked.
- Verify upload ownership, MIME checks, limits, malware review where appropriate and private storage.
- Implement idempotent approved deletion/retention jobs and synthetic integration tests for horizontal and vertical access.
