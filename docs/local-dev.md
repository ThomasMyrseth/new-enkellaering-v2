# Local development

You develop against a local copy of production. The Supabase CLI runs Postgres, the Supabase API, Storage and Studio in Docker, all bound to 127.0.0.1. `scripts/db-pull-prod.sh` copies the production `public` schema and data into it. The backend runs on `127.0.0.1:8080` and the frontend on `localhost:3000`.

> **Personal data.** The local copy holds real names, emails, phone numbers and addresses of parents, students and teachers. Keep it on your own machine:
> - Always start the stack with `scripts/supabase-start.sh`. A plain `supabase start` binds every port to 0.0.0.0, and the DB login is `postgres:postgres`.
> - Never share the DB or screenshots of real records.
> - For testing, use the `dev-teacher` / `dev-student` users, not real accounts.

## Guards (why local runs can't touch production)

`server/.env` points at production, and `app.py`, `alembic/env.py` and `supabase_client.py` call `load_dotenv()`, which fills every unset variable from it. So:

- **`scripts/dev-env.sh`** is sourced by every dev script. It loads `server/.env.local` and stops if:
  - a key from `server/.env` is missing in `.env.local`;
  - the DB or Supabase URL isn't local;
  - Cloud Tasks or Resend are configured;
  - `SECRET_KEY` equals production's.
- **`server/alembic/env.py`** refuses any non-local database unless `ALEMBIC_ALLOW_REMOTE=1` is set. Set it only when you migrate production on purpose.
- **`enqueue_email_task`** does nothing when `SERVICE_URL` or `CLOUD_TASKS_QUEUE` is empty.

## Needs

- Docker Desktop running
- Supabase CLI (`brew install supabase/tap/supabase`)
- `psql` (`brew install libpq`)
- The backend venv in `server/venv` (`python3.12 -m venv server/venv && server/venv/bin/pip install -r server/requirements.txt`)
- `server/.env`: the production settings, used only to read `POSTGRES_URL` for the copy

## First time

1. **Start the local stack:**
   ```bash
   scripts/supabase-start.sh
   ```
   It checks that the ports are bound to 127.0.0.1. `supabase status` shows the URLs and keys.
2. **Copy production into it, and add the test users `dev-teacher` and `dev-student`:**
   ```bash
   scripts/db-pull-prod.sh
   ```
3. **Create `server/.env.local`:**
   ```bash
   cp server/.env.local.example server/.env.local
   ```
   Fill in:
   - `SUPABASE_SERVICE_ROLE_KEY`: the service role / secret key from `supabase status`
   - `SECRET_KEY`: a new random value
   - `OPENAI_API_KEY`

   Leave the Cloud Tasks, Resend and GCP keys empty.
4. **Apply new migrations to the local DB:**
   ```bash
   scripts/alembic-local.sh upgrade head
   ```
5. **Run the backend:**
   ```bash
   scripts/dev-backend.sh
   ```
6. **Run the frontend:**
   ```bash
   cd enkellaering_ui && npm run dev
   ```
   `NEXT_PUBLIC_BASE_URL` falls back to `http://localhost:8080`.

## Logging in as a test user

The backend checks its own JWT, signed with `SECRET_KEY`.
1. Mint a token for a test user:
   ```bash
   scripts/dev-token.sh dev-teacher    # or dev-student
   ```
2. In the browser on `localhost:3000`, open DevTools → Application → Local Storage and set:
   - `token` = the printed token
   - `isAuthenticated` = `true`
   - `isTeacher` = `true` for dev-teacher, `false` for dev-student
3. Reload, then open `/min-side-laerer` or `/min-side`.

## Every day

From the repo root, in one terminal:

```bash
./dev.sh
```

It starts (or keeps) the local Supabase on 127.0.0.1, stops any earlier backend or frontend from this project, starts the backend on `127.0.0.1:8080` (log in `$TMPDIR/enkellaering-dev/backend.log`) and the frontend on `localhost:3000`. Ctrl+C stops the backend and the frontend. It refuses to start if another program holds port 3000 or 8080: the backend's CORS only allows `localhost:3000`.

## Useful

| What | How |
|---|---|
| Studio (browse tables, Storage) | http://127.0.0.1:54323 |
| psql into the local DB | `psql postgresql://postgres:postgres@127.0.0.1:54322/postgres` |
| Check that nothing listens on the network | `lsof -nP -iTCP -sTCP:LISTEN \| grep -E ':5432[0-9]\|:8080'` (all should be 127.0.0.1) |
| Refresh the copy from production | `scripts/db-pull-prod.sh` (replaces the local `public` schema; local-only data is lost) |
| Stop the stack | `supabase stop` (data is kept) |
| Wipe the stack | `supabase stop --no-backup` |

## What still talks to production

- **Login on the real login pages** goes through the production Firebase project. Prefer the dev users above.
- **Images** stored before the copy keep their production Storage URLs and load read-only. New uploads go to the local buckets (`enkellaering-images`, `enkellaering-resumes`, `quiz-images`).
- **`server/server_routes/config.py`** creates a Firestore client for the production project at import (see `TODO.md`).

## Auth emulator (sign-up and login without production Firebase)

Use this when testing sign-up, login or account deletion, so no production Firebase users are created or deleted.

1. Install once: `npm install -g firebase-tools` (the Auth emulator needs no Java).
2. Start it: `scripts/dev-auth-emulator.sh`. It listens on `127.0.0.1:9099` with the demo project `demo-enkellaering`, which cannot reach any real project. The emulator UI is on `127.0.0.1:4000`.
3. Backend: add `FIREBASE_AUTH_EMULATOR_HOST=127.0.0.1:9099` to `server/.env.local`, then `scripts/dev-backend.sh`. `server/app.py` then verifies emulator tokens with the demo project id.
4. Frontend: add `NEXT_PUBLIC_FIREBASE_AUTH_EMULATOR_HOST=127.0.0.1:9099` to `enkellaering_ui/.env.local`, then `npm run dev`. `app/auth/firebase.ts` connects to the emulator.

Users you create live only in the emulator and are gone when it stops. Remove both lines to go back to production Firebase.
