"""
Database configuration and session management.

This module initializes the SQLAlchemy engine and session factory for the app.
"""

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base
from typing import Generator
from ..core.config import get_settings

settings = get_settings()

# For SQLite, check_same_thread must be False for multithreaded FastAPI.
engine = create_engine(
    settings.database_url,
    connect_args={"check_same_thread": False} if settings.database_url.startswith("sqlite") else {},
    pool_pre_ping=True,
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

Base = declarative_base()


# PUBLIC_INTERFACE
def get_db() -> Generator:
    """Yield a database session and ensure proper teardown."""
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
