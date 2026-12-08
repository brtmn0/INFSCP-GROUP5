import os

import pytest
from dotenv import load_dotenv
from sqlalchemy import create_engine, insert, text
from sqlalchemy.orm import sessionmaker

from entity.base import Base

load_dotenv()

SERVER_URL = (
    f"postgresql+psycopg://{os.environ['DB_USER']}:{os.environ['DB_PASSWORD']}"
    f"@{os.environ['DB_HOST']}:{os.environ['DB_PORT']}"
)
DB_NAME = "database_test"

def db_prep():
    engine = create_engine(f"{SERVER_URL}/{os.environ['DB_NAME']}", isolation_level="AUTOCOMMIT")
    with engine.connect() as conn:
        conn.execute(text(f"DROP DATABASE IF EXISTS {DB_NAME}"))
        conn.execute(text(f"CREATE DATABASE {DB_NAME}"))
    engine.dispose()

@pytest.fixture(scope="session", autouse=True)
def db_session():
    db_prep()
    engine = create_engine(f"{SERVER_URL}/{DB_NAME}")
    Base.metadata.create_all(engine)

    SessionLocal = sessionmaker(bind=engine)
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
        engine.dispose()