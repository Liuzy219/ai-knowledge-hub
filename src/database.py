from sqlalchemy import create_engine
from sqlalchemy.orm import  declarative_base, sessionmaker
from contextlib import contextmanager

DATABASE_URL = "postgresql://localhost/ai_chat"

engine = create_engine(DATABASE_URL)
SessionLocal = sessionmaker(bind=engine)
Base = declarative_base()

@contextmanager
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
