"""Creates Golden Quill's database tables."""

from database import engine
from models import Base


Base.metadata.create_all(engine)

print("Database tables created")