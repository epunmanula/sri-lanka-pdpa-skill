# Supabase / PostgreSQL
- List tables, views, RPCs, storage buckets and functions that contain personal data. Enable RLS where public client access applies; use explicit policies for each operation and role. Avoid blanket policies for private data.
- Ensure both USING and WITH CHECK restrict ownership or authorized membership on UPDATE. Test anonymous, authenticated owner, non-owner and staff paths. A policy being present is not proof it is correct.
- Keep service-role credentials out of clients. Service-role actions bypass RLS; verify server authorization before use. Carefully review security-definer functions, search paths, EXECUTE privileges and views.
- Keep storage buckets private unless intentionally public. Scope object paths and metadata; short-lived signed URLs do not replace authorization.
- Review backups, Auth tables, audit events, realtime channels, migrations and retention. Implement reviewed deletion/anonymization; do not blindly cascade legally retained records.
- Use parameterized queries, scoped roles, TLS, and logs without identifiers wherever possible.
- See illustrative [RLS SQL](../examples/nextjs-supabase/owner-policy.sql). Run tests in an isolated, fictional database, not production.
