import os
import sys
from logging.config import fileConfig
from urllib.parse import urlparse

from dotenv import load_dotenv
from sqlalchemy import create_engine, pool

from alembic import context

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
load_dotenv()

from db.models import Base  # noqa: E402

# this is the Alembic Config object, which provides
# access to the values within the .ini file in use.
config = context.config

# Interpret the config file for Python logging.
# This line sets up loggers basically.
if config.config_file_name is not None:
    fileConfig(config.config_file_name)

# Read directly from the environment rather than routing through
# config.set_main_option — configparser interprets "%" in the ini value as
# interpolation syntax, which breaks on the URL-encoded password.
DATABASE_URL = os.environ["POSTGRES_URL"]

# Guard: server/.env points at production, and load_dotenv() above silently fills POSTGRES_URL from it.
# Migrating production must be a deliberate choice, so it needs ALEMBIC_ALLOW_REMOTE=1.
_db_host = urlparse(DATABASE_URL).hostname or ""
if _db_host not in ("127.0.0.1", "localhost") and os.environ.get("ALEMBIC_ALLOW_REMOTE") != "1":
    raise SystemExit(
        f"Refusing to run migrations against remote database host {_db_host!r}. "
        "Use scripts/alembic-local.sh for the local DB, or set ALEMBIC_ALLOW_REMOTE=1 to migrate production on purpose."
    )

target_metadata = Base.metadata


def run_migrations_offline() -> None:
    """Run migrations in 'offline' mode.

    This configures the context with just a URL
    and not an Engine, though an Engine is acceptable
    here as well.  By skipping the Engine creation
    we don't even need a DBAPI to be available.

    Calls to context.execute() here emit the given string to the
    script output.

    """
    context.configure(
        url=DATABASE_URL,
        target_metadata=target_metadata,
        literal_binds=True,
        dialect_opts={"paramstyle": "named"},
    )

    with context.begin_transaction():
        context.run_migrations()


def run_migrations_online() -> None:
    """Run migrations in 'online' mode.

    In this scenario we need to create an Engine
    and associate a connection with the context.

    """
    connectable = create_engine(DATABASE_URL, poolclass=pool.NullPool)

    with connectable.connect() as connection:
        context.configure(
            connection=connection, target_metadata=target_metadata
        )

        with context.begin_transaction():
            context.run_migrations()


if context.is_offline_mode():
    run_migrations_offline()
else:
    run_migrations_online()
