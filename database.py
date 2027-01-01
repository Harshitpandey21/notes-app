from sqlalchemy import create_engine #import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker # import sessionmaker
import os # import os

DATABASE_URL = os.getenv("DATABASE_URL", "sqlite:///./notes.db") # SQLite database URL

connect_args = {"check_same_thread": False} if DATABASE_URL.startswith("sqlite") else {}

engine = create_engine(DATABASE_URL, connect_args=connect_args) #engine

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine) # local session

Base = declarative_base()


def get_db():
    db = SessionLocal() # database
    try:
        yield db
    finally:
        db.close() # get db function
