"""Shared test setup for the pensum tests.

server_routes.config builds a Firestore client at import, which needs GCP credentials. The pensum routes never
use Firestore, so import config once with google.cloud.firestore.Client stubbed, then restore the real class.
This lets any route test file run on its own (and in CI) without credentials.

It also blanks the production-only settings first (see below), so no test can reach production.
"""

import os
import sys
from urllib.parse import urlsplit

# Must run before ANY server import. app.py, server_routes/email.py and others call load_dotenv(), which fills every
# unset key from server/.env (production). An explicitly set key, even an empty one, is never overwritten. Without this,
# a test that registers a lesson could enqueue a real Cloud Task or send a real email via Resend to a real parent, or
# sign test tokens with the production SECRET_KEY.
os.environ.update(
    SERVICE_URL="",
    CLOUD_TASKS_QUEUE="",
    TASKS_INVOKER_SA="",
    RESEND_API_KEY="",
    SECRET_KEY="pensum-tests-only-secret",
)
os.environ.setdefault("POSTGRES_URL", "postgresql://postgres:postgres@127.0.0.1:54322/postgres")
os.environ.setdefault("SUPABASE_URL", "http://127.0.0.1:54321")
# supabase_client.py (imported via db.inserts) needs a key; without this line, load_dotenv fills in the
# production service-role key.
os.environ.setdefault("SUPABASE_SERVICE_ROLE_KEY", "local-tests-dummy-key")
for _key in ("POSTGRES_URL", "SUPABASE_URL"):
    # the parsed host, not a substring: "…@prod-host/db?x=127.0.0.1" must not pass
    if urlsplit(os.environ[_key]).hostname not in ("127.0.0.1", "localhost"):
        raise RuntimeError(f"REFUSING to run tests: {_key} is not local. Unset it or point it at the local Supabase.")

if "server_routes.config" not in sys.modules:
    from google.cloud import firestore

    _real_client = firestore.Client
    firestore.Client = lambda *a, **k: object()
    try:
        import server_routes.config  # noqa: F401
    finally:
        firestore.Client = _real_client

# tasks_client builds a Cloud Tasks client at import (needs GCP credentials). Tests get an inert stand-in for the
# whole run, so even a test that forgets to stub enqueue_email_task can never create a real task.
if "server_routes.tasks_client" not in sys.modules:
    from google.cloud import tasks_v2

    _real_tasks = tasks_v2.CloudTasksClient
    tasks_v2.CloudTasksClient = lambda *a, **k: object()
    try:
        import server_routes.tasks_client  # noqa: F401
    finally:
        tasks_v2.CloudTasksClient = _real_tasks
