import os
from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker

IS_TEST = os.getenv("TEST_MODE", "false").lower() == "true"

if IS_TEST:
    DATABASE_URL = "sqlite:///./test.db"  
else:
    DATABASE_URL = "postgresql+psycopg2://postgres:0000@localhost:5432/healthsearch"

engine = create_engine(
    DATABASE_URL,
    connect_args={"check_same_thread": False} if IS_TEST else {}
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
