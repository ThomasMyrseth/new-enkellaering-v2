import os
import threading
from contextlib import contextmanager
from typing import Iterator

from flask import g
from sqlalchemy import create_engine
from sqlalchemy.orm import Session, sessionmaker

_engine = None
_SessionLocal = None
_engine_lock = threading.Lock()  # gthread: two threads must not each build an engine and pool


def _get_engine():
    global _engine, _SessionLocal
    if _engine is not None:
        return _engine
    with _engine_lock:
        if _engine is None:
            database_url = os.environ["POSTGRES_URL"]
            _SessionLocal = sessionmaker(
                bind=create_engine(
                    database_url,
                    pool_pre_ping=True,
                    pool_size=5,
                    max_overflow=5,
                    pool_recycle=300,
                ),
                expire_on_commit=False,
            )
            _engine = _SessionLocal.kw["bind"]  # set last: other threads only skip the lock once both exist
    return _engine


def get_session() -> Session:
    """Returns the current request's SQLAlchemy session, creating it if needed."""
    if "db_session" not in g:
        _get_engine()
        g.db_session = _SessionLocal()
    return g.db_session


@contextmanager
def session_scope() -> Iterator[Session]:
    """A short-lived session in its own transaction: commits on success, rolls back on error, always closes.

    Use this instead of get_session() around slow work (e.g. an LLM call), so no pooled connection
    or open transaction is held while waiting.
    """
    _get_engine()
    session = _SessionLocal()
    try:
        yield session
        session.commit()
    except Exception:
        session.rollback()
        raise
    finally:
        session.close()


def close_session(exception=None) -> None:
    session = g.pop("db_session", None)
    if session is not None:
        if exception is not None:
            session.rollback()
        session.close()


def init_app(app) -> None:
    app.teardown_appcontext(close_session)
