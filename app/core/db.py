from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

from app.core.config import settings

Base = declarative_base()

engine = create_engine(
    settings.DATABASE_URL,
    future = True,
    echo = True # Remember to turn off eventually
)

SessionLocal = sessionmaker(
    bind = engine,
    autoflush = False,
    autocommit = False,
    future = True
)

def get_db():
    db = SessionLocal()
    
    try:
        yield db
    finally:
        db.close()