-- Illustrative example for a fresh test schema only; do not run in production unchanged.
create table public.example_preferences (
  id uuid primary key default gen_random_uuid(),
  user_id uuid not null default auth.uid() references auth.users(id) on delete cascade,
  theme text not null check (theme in ('light','dark','system'))
);
alter table public.example_preferences enable row level security;
revoke all on public.example_preferences from anon;
grant select, insert, update, delete on public.example_preferences to authenticated;
create policy example_select_own on public.example_preferences for select to authenticated
using (user_id = (select auth.uid()));
create policy example_insert_own on public.example_preferences for insert to authenticated
with check (user_id = (select auth.uid()));
create policy example_update_own on public.example_preferences for update to authenticated
using (user_id = (select auth.uid())) with check (user_id = (select auth.uid()));
create policy example_delete_own on public.example_preferences for delete to authenticated
using (user_id = (select auth.uid()));
