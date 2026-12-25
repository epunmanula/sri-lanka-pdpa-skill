# React / Vite SPA
- The client is untrusted; don't enforce roles or data ownership only through React routes or state.
- VITE-prefixed environment variables are public. Keep service-role keys, privileged API and signing secrets server-side.
- Minimize localStorage and IndexedDB; never assume either provides encryption at rest. Avoid retaining session tokens or sensitive records unnecessarily; test page reload, logout and account switch.
- Render only scoped API payloads; clear cached records and queries when the user changes. Do not embed real demo records.
- Make privacy choices accessible; optional telemetry should follow documented processing conditions.
- Review dependencies for external resources and tracking; use CSP as defense-in-depth. Verify through network inspection with synthetic accounts.
