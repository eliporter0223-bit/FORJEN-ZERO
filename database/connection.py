from sqlalchemy import create_engine
from backend.config import settings


# Initialize the database engine
engine = None

if settings.DATABASE_URL:
    engine = create_engine(
        settings.DATABASE_URL,
        pool_pre_ping=True,
        echo=False
    )