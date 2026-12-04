#!/usr/bin/env bash
# Runs Alembic against the LOCAL database. Usage: scripts/alembic-local.sh upgrade head
set -euo pipefail
source "$(dirname "$0")/dev-env.sh"

cd "$ROOT/server"
exec venv/bin/alembic "$@"
