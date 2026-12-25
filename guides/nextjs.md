# Next.js privacy implementation
- Map Server Components, Actions, API routes, middleware, analytics and client bundles. Client-visible `NEXT_PUBLIC_*` variables must not contain secrets.
- Derive user identity server-side from an authenticated session; check resource ownership/role on every mutation and read. Middleware and hidden buttons alone are not authorization.
- Validate and allowlist inputs and returned fields. Avoid sensitive query parameters or revealing account existence in errors.
- For private pages/API responses prevent shared caching; verify header/cache behavior and redirects. Fetch private data server-side, not embedded in HTML/metadata.
- Store session tokens with framework-supported secure HttpOnly cookies; use CSRF protections appropriate to the method and deployment.
- Restrict file downloads to authorized users; use private storage and short-lived signed URLs. Do not allow arbitrary path/URL fetches.
- Test an authenticated user cannot read/update another user's object or admin routes. Run production build; inspect client bundle for server secrets.
- Review provider telemetry, regions, image optimization and server logs in vendor register.
