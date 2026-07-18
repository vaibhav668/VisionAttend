"""
SQLAlchemy connection sessions configuration interfaces.
"""
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from ..core.config import settings

# Engine setup
engine = create_engine(settings.DATABASE_URL, pool_pre_ping=True)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

def get_db_session():
    """DB Session injection callback."""
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
