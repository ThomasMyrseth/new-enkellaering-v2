# Sourced by every local dev script (dev-backend.sh, alembic-local.sh, dev-token.sh).
# Loads server/.env.local and stops if anything could still reach production.
#
# Why: app.py, alembic/env.py and supabase_client.py call load_dotenv(), which fills every
# variable that is NOT already set from server/.env — and server/.env is production.

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
ENV_LOCAL="$ROOT/server/.env.local"
ENV_PROD="$ROOT/server/.env"

_dev_env_fail() {
  echo "dev-env: $*" >&2
  exit 1
}

[ -f "$ENV_LOCAL" ] || _dev_env_fail "missing server/.env.local (copy server/.env.local.example, see docs/local-dev.md)"

# Every key in server/.env must also be in server/.env.local (empty is fine), so nothing falls back to prod.
if [ -f "$ENV_PROD" ]; then
  missing="$(comm -23 \
    <(grep -oE '^[[:space:]]*[A-Za-z_][A-Za-z0-9_]*[[:space:]]*=' "$ENV_PROD" | tr -d ' \t=' | sort -u) \
    <(grep -oE '^[[:space:]]*[A-Za-z_][A-Za-z0-9_]*[[:space:]]*=' "$ENV_LOCAL" | tr -d ' \t=' | sort -u) | tr '\n' ' ')"
  [ -z "$missing" ] || _dev_env_fail "server/.env.local is missing these keys from server/.env: $missing"
fi

set -a
# shellcheck disable=SC1090
source "$ENV_LOCAL"
set +a

case "${POSTGRES_URL:-}" in
  *@127.0.0.1:*|*@localhost:*) ;;
  *) _dev_env_fail "POSTGRES_URL in server/.env.local must point at the local DB (127.0.0.1:54322)" ;;
esac
case "${SUPABASE_URL:-}" in
  http://127.0.0.1:*|http://localhost:*) ;;
  *) _dev_env_fail "SUPABASE_URL in server/.env.local must point at the local stack (http://127.0.0.1:54321)" ;;
esac
[ -z "${SERVICE_URL:-}" ] && [ -z "${CLOUD_TASKS_QUEUE:-}" ] || _dev_env_fail "SERVICE_URL and CLOUD_TASKS_QUEUE must be empty locally"
[ -z "${RESEND_API_KEY:-}" ] || _dev_env_fail "RESEND_API_KEY must be empty locally (it would send real emails)"
[ -n "${SECRET_KEY:-}" ] || _dev_env_fail "set a local SECRET_KEY in server/.env.local"
if [ -f "$ENV_PROD" ] && [ "$SECRET_KEY" = "$(grep '^SECRET_KEY=' "$ENV_PROD" | cut -d= -f2- | tr -d '"')" ]; then
  _dev_env_fail "SECRET_KEY in server/.env.local must differ from production (local tokens must not work in prod)"
fi
