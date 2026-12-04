#!/usr/bin/env bash
# Prints a login token for a LOCAL test user, signed with the local SECRET_KEY.
# Usage: scripts/dev-token.sh dev-teacher   (or dev-student)
# In the browser (localhost:3000), set localStorage: token=<token>, isAuthenticated=true,
# isTeacher=true for dev-teacher or false for dev-student.
set -euo pipefail
source "$(dirname "$0")/dev-env.sh"

USER_ID="${1:?usage: scripts/dev-token.sh <dev-teacher|dev-student>}"
case "$USER_ID" in
  dev-*) ;;
  *) echo "Only local dev-* test users get tokens from this script." >&2; exit 1 ;;
esac

cd "$ROOT/server"
exec venv/bin/python -c '
import os, sys, jwt
from datetime import datetime, timedelta, timezone
now = datetime.now(timezone.utc)
print(jwt.encode({"user_id": sys.argv[1], "iat": now, "exp": now + timedelta(hours=12)}, os.environ["SECRET_KEY"], algorithm="HS256"))
' "$USER_ID"
