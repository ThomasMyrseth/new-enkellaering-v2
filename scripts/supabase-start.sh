#!/usr/bin/env bash
# Starts the local Supabase stack with every port bound to 127.0.0.1.
# A plain `supabase start` binds to 0.0.0.0, which would expose the prod copy
# (real personal data, login postgres:postgres) to everyone on your network.
set -euo pipefail
cd "$(dirname "$0")/.."

docker network inspect sb_local >/dev/null 2>&1 || \
  docker network create -o com.docker.network.bridge.host_binding_ipv4=127.0.0.1 sb_local >/dev/null

supabase start --network-id sb_local

exposed="$(lsof -nP -iTCP -sTCP:LISTEN 2>/dev/null | grep -E ':5432[0-9] ' | grep -v '127.0.0.1' || true)"
if [ -n "$exposed" ]; then
  echo "WARNING: some Supabase ports are not bound to 127.0.0.1. Stopping the stack." >&2
  echo "$exposed" >&2
  supabase stop
  exit 1
fi
echo "Supabase is running on 127.0.0.1 only."
