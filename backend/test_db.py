
from sqlalchemy import text
from database import engine

try:
    with engine.connect() as connection:

        result = connection.execute(text("SELECT 1"))

        print("Database Connection Successful!")
        print("Test Query Result:", result.scalar())

except Exception as error:

    print("Database Connection Failed!")
    print("Error:", error)
