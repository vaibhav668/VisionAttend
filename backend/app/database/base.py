"""
SQLAlchemy model mapping base interface definition.
"""
from sqlalchemy.orm import declarative_base

# Shared declarative base class inherited by models
Base = declarative_base()
