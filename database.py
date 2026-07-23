"""Creates the connection between Golden Quill and PostgreSQL."""

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker


DATABASE_URL = (
    "postgresql+psycopg://"
    "golden_user:local_password@localhost:5432/golden_quill_db"
)

engine = create_engine(DATABASE_URL)

SessionLocal = sessionmaker(bind=engine)

