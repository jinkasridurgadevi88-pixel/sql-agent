
from sqlalchemy import create_engine, text
from sql_agent.config import DATABASE_URL


# Create database connection
engine = create_engine(DATABASE_URL)


# Test database connection
def test_connection():
    try:
        with engine.connect() as connection:
            result = connection.execute(text("SELECT 1"))
            print("MySQL connection successful!")
            print("Test result:", result.scalar())

    except Exception as e:
        print("Database connection failed:", e)
