#!/usr/bin/env bash
# Runs the Flask backend against the local Supabase stack (see docs/local-dev.md).
set -euo pipefail
source "$(dirname "$0")/dev-env.sh"

cd "$ROOT/server"
# 127.0.0.1 only: the local DB holds a copy of real personal data.
exec venv/bin/python -m flask --app app run --host 127.0.0.1 --port "${PORT:-8080}"
