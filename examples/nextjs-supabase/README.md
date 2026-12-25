# Illustrative Next.js / Supabase example

The SQL demonstrates ownership-based access for a minimal fictional saved-preferences table. It assumes a Supabase-style auth schema and authenticated role, and is not a production migration.

Review authentication, existing policies, grants, function privileges, backup retention, deletion, and tenant requirements before adapting. In a fresh isolated test project use two synthetic test users: A creates a row, A can read/update it, B cannot read/update/delete A's row, anonymous cannot read it, A cannot change ownership to B. Do not apply to actual user data.
