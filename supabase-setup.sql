-- Run this once in Supabase: SQL Editor -> New query -> paste -> Run.
-- Then: Authentication -> Providers -> Email -> turn OFF "Allow new users to sign up",
-- and create ONE admin user under Authentication -> Users (your email + a strong password).
-- Finally put your Project URL and anon public key into CONFIG.supabase in index.html.

create table if not exists public.rsvps (
  id          uuid primary key default gen_random_uuid(),
  name        text    not null check (char_length(name) between 1 and 120),
  attending   boolean not null,
  guests      int     not null default 1 check (guests between 0 and 20),
  message     text    check (char_length(message) <= 1000),
  created_at  timestamptz not null default now()
);

alter table public.rsvps enable row level security;

-- Any guest (not signed in) may add a reply, but cannot read anyone's.
create policy "guests can add rsvp" on public.rsvps
  for insert to anon, authenticated with check (true);

-- Only the signed-in admin can read and delete.
create policy "admin can read rsvps" on public.rsvps
  for select to authenticated using (true);

create policy "admin can delete rsvps" on public.rsvps
  for delete to authenticated using (true);


-- NOTE: the live project uses an admin allow-list instead of "any signed-in user" (the project is shared with another app):
--   table public.wedding_admins(email) + function public.is_wedding_admin(); only listed emails can read/delete RSVPs.
--   The rsvps table also has a `side` column (groom/bride/both/food).

-- ---- Quick-code admin (replaces the email login) ----
-- The code is checked inside the database; only its SHA-256 hash is stored and it never appears in the website source.
-- Change it with:  update public.wedding_admin_code set code_hash = encode(sha256(convert_to('NEWCODE','utf8')),'hex');
-- Tables/functions: public.wedding_admin_code, public._wedding_code_ok(text), public.rsvps_list(text), public.rsvps_delete(text, uuid)
-- (see the migration "wedding_quick_code_admin" in the project for the full definitions)

-- Visitor tracking (already applied): rsvps.vid/guest columns, tables wedding_visitors and wedding_visit_log,
-- functions wedding_track(...) (anon) and wedding_analytics(p_code) (code protected).

-- Guest and meal tracker (already applied): table wedding_guests, wedding_guest_batches,
-- functions guests_list / guests_save_all / guests_update / guests_delete (all protected by the quick code).
