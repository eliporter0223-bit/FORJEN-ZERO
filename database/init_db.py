from database.connection import engine
from database.models import Base


def initialize_database():
    if engine is None:
        raise RuntimeError("Database connection is not configured.")

    Base.metadata.create_all(bind=engine)

    print("FORJEN ZERO database tables created successfully!")


if __name__ == "__main__":
    initialize_database()