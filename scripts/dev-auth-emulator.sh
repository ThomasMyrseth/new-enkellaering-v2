#!/usr/bin/env bash
# Starts the Firebase Auth emulator for local dev (see docs/local-dev.md, "Auth emulator").
# Demo project id: the emulator cannot reach any real Firebase project.
set -euo pipefail
exec firebase emulators:start --only auth --project "${FIREBASE_EMULATOR_PROJECT:-demo-enkellaering}"
