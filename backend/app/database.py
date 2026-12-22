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

# with engine.connect() as connection:
#     print("Successfully connected to PostgreSQL!")

#     statement = text("SELECT 1")
#     result = connection.execute(statement)
#     print(result.scalar_one())
