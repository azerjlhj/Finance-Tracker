from sqlalchemy.engine import URL, create_engine
from app.config import (
    DB_USER,
    DB_PASSWORD,
    DB_HOST,
    DB_PORT,
    DB_NAME,
)

DATABASE_URL = URL.create(
    drivername="postgresql+psycopg",
    username=DB_USER,
    password=DB_PASSWORD,
    host=DB_HOST,
    port=DB_PORT,
    database=DB_NAME
)

engine = create_engine(DATABASE_URL)

# The with statement ensures automatic resource cleanup,
# even if an exception occurs.
# with engine.connect() as connection:
#     print("Successfully connected to PostgreSQL!")

#     # Obtain a database connection and automatically release it
#     # back to the connection pool when exiting the block.

#     statement = text("SELECT 1")
#     result = connection.execute(statement)
#     print(result.scalar_one())
