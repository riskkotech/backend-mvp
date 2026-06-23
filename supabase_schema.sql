-- ─────────────────────────────────────────────────────────────
--  RISKKO — Supabase schema
--  Run this in Supabase dashboard > SQL Editor
-- ─────────────────────────────────────────────────────────────

-- Waitlist submissions (from /landing/waitlist)
create table if not exists public.waitlist (
  id          uuid        default gen_random_uuid() primary key,
  nombre      text        not null,
  email       text        not null,
  despacho    text        not null,
  clientes    text,
  sistema     text,
  frustracion text,
  created_at  timestamptz default now() not null
);

-- Prevent duplicate email signups
create unique index if not exists waitlist_email_idx on public.waitlist (email);

-- Contact form submissions (from /landing/contact)
create table if not exists public.contact (
  id         uuid        default gen_random_uuid() primary key,
  nombre     text        not null,
  empresa    text        not null,
  email      text        not null,
  mensaje    text        not null,
  created_at timestamptz default now() not null
);

-- ── Row Level Security ────────────────────────────────────────
-- The backend uses the Secret key so it bypasses RLS.
-- Enable RLS to block direct client access.

alter table public.waitlist enable row level security;
alter table public.contact  enable row level security;

-- No public SELECT — only the backend (secret key) can read.
-- INSERT is handled server-side so no client policy needed.
