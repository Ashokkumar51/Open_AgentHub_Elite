import os
from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker

DATABASE_URL = os.getenv("postgresql://agenthub_db_hthy_user:pv5fJ8l0Gxqo25Zq5GXFSFNLnFbt10MX@dpg-d6ivu624d50c73aq9d4g-a.singapore-postgres.render.com/agenthub_db_hthy")

engine = create_engine(DATABASE_URL)

SessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine
)

Base = declarative_base()