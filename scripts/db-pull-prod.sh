#!/usr/bin/env bash
# Copies the production `public` schema and its data into the local Supabase stack,
# then adds two local test users (dev-teacher, dev-student).
#
# WARNING: the copy contains real personal data (parents, students, teachers).
# It stays on this machine: start the stack with scripts/supabase-start.sh (127.0.0.1 only).
# The dumps go to a temp folder outside the repo and are deleted when this script exits.
#
# Usage: scripts/supabase-start.sh && scripts/db-pull-prod.sh
set -euo pipefail

ROOT="$(cd "$(dirname "$0")/.." && pwd)"
LOCAL_URL="postgresql://postgres:postgres@127.0.0.1:54322/postgres"

PROD_URL="$(grep '^POSTGRES_URL=' "$ROOT/server/.env" | cut -d= -f2- | tr -d '"')"
if [ -z "$PROD_URL" ]; then
  echo "POSTGRES_URL not found in server/.env" >&2
  exit 1
fi
# The app uses the transaction pooler (:6543); pg_dump needs a session-mode connection (:5432).
PROD_SESSION_URL="${PROD_URL/:6543/:5432}"

if ! (cd "$ROOT" && supabase status >/dev/null 2>&1); then
  echo "The local Supabase stack is not running. Run scripts/supabase-start.sh first." >&2
  exit 1
fi
if lsof -nP -iTCP:54322 -sTCP:LISTEN 2>/dev/null | grep -q -v -e '127.0.0.1' -e COMMAND; then
  echo "The local DB is not bound to 127.0.0.1 only. Restart it with scripts/supabase-start.sh." >&2
  exit 1
fi

DUMPS="$(mktemp -d)"
chmod 700 "$DUMPS"
trap 'rm -rf "$DUMPS"' EXIT

echo "Dumping production schema (public) ..."
(cd "$ROOT" && supabase db dump --db-url "$PROD_SESSION_URL" --schema public -f "$DUMPS/schema.sql")
echo "Dumping production data (public) ..."
(cd "$ROOT" && supabase db dump --db-url "$PROD_SESSION_URL" --schema public --data-only --use-copy -f "$DUMPS/data.sql")

echo "Replacing the local public schema ..."
psql "$LOCAL_URL" -q -v ON_ERROR_STOP=1 --single-transaction \
  -c "drop schema if exists public cascade" \
  -c "create schema public" \
  -c "alter schema public owner to pg_database_owner" \
  -c "grant usage on schema public to postgres, anon, authenticated, service_role" \
  -c "grant all on schema public to postgres, service_role" \
  -f "$DUMPS/schema.sql" \
  -f "$DUMPS/data.sql"

echo "Adding local test users (dev-teacher, dev-student) ..."
psql "$LOCAL_URL" -q -v ON_ERROR_STOP=1 <<'SQL'
insert into public.teachers (user_id, firstname, lastname, email, created_at, admin, status)
values ('dev-teacher', 'Test', 'Lærer', 'dev-teacher@localhost', now(), false, 'active')
on conflict (user_id) do nothing;
insert into public.students (user_id, created_at, firstname_parent, lastname_parent, email_parent,
                             firstname_student, lastname_student, status)
values ('dev-student', now(), 'Test', 'Forelder', 'dev-student@localhost', 'Test', 'Elev', 'active')
on conflict (user_id) do nothing;
SQL

echo "Done. Local copy:"
psql "$LOCAL_URL" -tA -c "select 'teachers: ' || count(*) from public.teachers union all select 'students: ' || count(*) from public.students union all select 'alembic: ' || version_num from public.alembic_version"
