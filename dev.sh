#!/usr/bin/env bash
# Starts the whole local stack in one terminal:
#   local Supabase (copy of prod, 127.0.0.1 only) -> backend on 127.0.0.1:8080 -> frontend on localhost:3000
# Ctrl+C stops the backend and frontend. Supabase keeps running (stop it with `supabase stop`).
# Usage: ./dev.sh        Details: docs/local-dev.md
set -euo pipefail

ROOT="$(cd "$(dirname "$0")" && pwd)"
LOG_DIR="${TMPDIR:-/tmp}/enkellaering-dev"
BACKEND_LOG="$LOG_DIR/backend.log"
mkdir -p "$LOG_DIR"

# Stop an earlier backend/frontend from THIS project on a port. Never touches other projects.
free_port() {
  local port=$1 pid cwd
  for pid in $(lsof -nP -t -iTCP:"$port" -sTCP:LISTEN 2>/dev/null | sort -u); do
    cwd="$(lsof -a -p "$pid" -d cwd -Fn 2>/dev/null | sed -n 's/^n//p')"
    case "$cwd" in
      "$ROOT"*)
        echo "Stopping old $(ps -o comm= -p "$pid" | xargs basename) on :$port (pid $pid)"
        kill "$pid" 2>/dev/null || true
        ;;
      *)
        echo "Port $port is used by another program (pid $pid, $cwd). Stop it first: the backend only allows localhost:3000 and :8080." >&2
        exit 1
        ;;
    esac
  done
  for _ in $(seq 1 20); do
    lsof -nP -t -iTCP:"$port" -sTCP:LISTEN >/dev/null 2>&1 || return 0
    sleep 0.5
  done
  echo "Port $port is still in use." >&2
  exit 1
}

docker info >/dev/null 2>&1 || { echo "Docker is not running. Start Docker Desktop first." >&2; exit 1; }

echo "== Supabase (local copy of prod, 127.0.0.1 only)"
"$ROOT/scripts/supabase-start.sh" | tail -1

echo "== Backend"
# `next dev` runs as a parent node process plus a next-server child; stop both
pkill -f "$ROOT/enkellaering_ui/node_modules/.bin/next dev" 2>/dev/null || true
free_port 8080
free_port 3000
"$ROOT/scripts/dev-backend.sh" >"$BACKEND_LOG" 2>&1 &
BACKEND_PID=$!
trap 'echo; echo "Stopping backend (pid $BACKEND_PID)"; kill "$BACKEND_PID" 2>/dev/null || true' EXIT

for _ in $(seq 1 40); do
  if ! kill -0 "$BACKEND_PID" 2>/dev/null; then
    echo "The backend stopped while starting. Last lines of $BACKEND_LOG:" >&2
    tail -20 "$BACKEND_LOG" >&2
    exit 1
  fi
  [ "$(curl -s -o /dev/null -w '%{http_code}' http://127.0.0.1:8080/pensum/catalog)" = "200" ] && break
  sleep 0.5
done
echo "Backend: http://127.0.0.1:8080 (log: $BACKEND_LOG)"

cat <<EOF
== Frontend: http://localhost:3000
   Log in as a test user: scripts/dev-token.sh dev-teacher   (or dev-student)
   then in the browser console on localhost:3000:
   localStorage.setItem('token','<TOKEN>'); localStorage.setItem('isAuthenticated','true'); localStorage.setItem('isTeacher','true'); location.href='/min-side-laerer'
   Ctrl+C stops the frontend and the backend.

EOF
cd "$ROOT/enkellaering_ui"
npm run dev -- --port 3000
