from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base
from .core import get_settings

settings = get_settings()  # load app settings

# SQLAlchemy engine and session
engine = create_engine(settings.DATABASE_URL, future=True)
SessionLocal = sessionmaker(bind=engine, autoflush=False, autocommit=False, future=True)
Base = declarative_base()


# Dependency for FastAPI routes
def get_db():
    db = SessionLocal()
    try:
        yield db  # provide DB session
    finally:
        db.close()  # close session after request
