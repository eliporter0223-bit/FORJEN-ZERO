from sqlalchemy import text
from database.connection import engine


def test_database_connection():
    if engine is None:
        print("Database URL is missing.")
        return

    try:
        with engine.connect() as connection:
            result = connection.execute(text("SELECT version()"))

            print("FORJEN ZERO database connection successful!")
            print(result.scalar())

    except Exception as error:
        print("Database connection failed:")
        print(error)


if __name__ == "__main__":
    test_database_connection()