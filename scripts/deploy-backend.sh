#!/usr/bin/env bash
# Builds server/ and deploys it to Cloud Run.
# Usage: scripts/deploy-backend.sh            deploy; stops if production has migrations pending
#        scripts/deploy-backend.sh --migrate  run pending Alembic migrations on production first
#
# Env vars are NOT passed here: a new Cloud Run revision keeps the env vars of
# the previous one, so no secrets live in this script or your shell history.
# To change one: gcloud run services update enkellaering-service \
#   --region=europe-west2 --update-env-vars KEY=VALUE
set -euo pipefail

ROOT="$(cd "$(dirname "$0")/.." && pwd)"
PROJECT=enkel-laering
REGION=europe-west2
SERVICE=enkellaering-service
REPO="$REGION-docker.pkg.dev/$PROJECT/enkellaering-docker-repo/enkellaering-flask-app"

cd "$ROOT"
# The build uploads the working tree, so only deploy what is committed.
if [ -n "$(git status --porcelain -- server)" ]; then
  echo "server/ has uncommitted changes. Commit or stash them first." >&2
  exit 1
fi
TAG="$REPO:$(git rev-parse --short HEAD)"

MIGRATE=0
[ "${1:-}" = "--migrate" ] && MIGRATE=1

# Production DB: POSTGRES_URL from server/.env, on the session port (:5432), since DDL
# should not go through the transaction pooler (:6543) the app uses.
PROD_URL="$(grep '^POSTGRES_URL=' "$ROOT/server/.env" | cut -d= -f2- | tr -d '"')"
[ -n "$PROD_URL" ] || { echo "POSTGRES_URL not found in server/.env" >&2; exit 1; }
prod_alembic() {
  (cd "$ROOT/server" && POSTGRES_URL="${PROD_URL/:6543/:5432}" ALEMBIC_ALLOW_REMOTE=1 venv/bin/alembic "$@")
}
revs() { grep -oE '^[0-9a-f]{12}' | sort | paste -sd' ' -; }

# Stop if the DB can't be read: an empty "current" would otherwise look like a fresh DB.
CURRENT="$(prod_alembic current 2>/dev/null | revs)" || { echo "Could not read the production DB version." >&2; exit 1; }
HEADS="$(prod_alembic heads 2>/dev/null | revs)" || { echo "Could not read Alembic heads." >&2; exit 1; }

if [ "$CURRENT" != "$HEADS" ]; then
  echo "Production DB is at: ${CURRENT:-<none>}. Code expects: $HEADS."
  echo "Pending migrations:"
  # The range includes the migration the DB is already at; drop that line.
  prod_alembic history -r "${CURRENT:-base}:heads" 2>/dev/null | grep -v -- "-> ${CURRENT:-none}[ ,]" || true
  echo
  echo "SQL these migrations run (offline render, the DB is not touched):"
  echo "----------------------------------------------------------------"
  prod_alembic upgrade "${CURRENT:+$CURRENT:}head" --sql 2>/dev/null
  echo "----------------------------------------------------------------"
  if [ "$MIGRATE" != 1 ]; then
    echo "Run again with --migrate to apply them before deploying." >&2
    exit 1
  fi
  echo
  echo "This changes the PRODUCTION database. Supabase keeps daily backups; check yours first."
  read -r -p "Type 'migrate' to run the SQL above on production: " ok
  [ "$ok" = "migrate" ] || { echo "Stopped. Nothing changed."; exit 1; }
  prod_alembic upgrade head
  echo "Production DB is now at: $(prod_alembic current 2>/dev/null | revs)"
else
  echo "Production DB is up to date ($HEADS)."
fi

echo "Deploying $(git log --oneline -1) from branch $(git branch --show-current)."
read -r -p "Deploy now? [y/N] " ok
[ "$ok" = "y" ] || { echo "Stopped. Nothing deployed."; exit 1; }

gcloud builds submit server --project="$PROJECT" --tag="$TAG"
gcloud artifacts docker tags add "$TAG" "$REPO:latest" --quiet

gcloud run deploy "$SERVICE" \
  --project="$PROJECT" \
  --image="$TAG" \
  --region="$REGION" \
  --platform=managed \
  --allow-unauthenticated \
  --timeout=300s

gcloud run services describe "$SERVICE" --project="$PROJECT" --region="$REGION" \
  --format='value(status.url,status.latestReadyRevisionName)'
