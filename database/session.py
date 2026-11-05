from sqlalchemy.orm import sessionmaker
from database.connection import engine


if engine is None:
    raise RuntimeError(
        "Database connection is not configured. Check your .env file."
    )


SessionLocal = sessionmaker(
    bind=engine,
    autoflush=False,
    expire_on_commit=False
)