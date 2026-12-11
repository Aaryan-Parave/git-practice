import os

from dotenv import load_dotenv
from sqlalchemy import create_engine
from sqlalchemy.orm import declarative_base, sessionmaker

load_dotenv()

# Update DATABASE_URL in your .env file to match your MySQL/MariaDB username
# and password. The university_db database must be created separately.
DATABASE_URL = os.getenv(
    "DATABASE_URL",
    "mysql+pymysql://root:Password@localhost/university_db",
)

engine = create_engine(DATABASE_URL, pool_pre_ping=True)

SessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine,
)

Base = declarative_base()


def get_db():
    """Provide one database session for each API request."""
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
