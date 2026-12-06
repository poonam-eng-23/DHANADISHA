import os
from pathlib import Path

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

BASE_DIR = Path(__file__).resolve().parent

if os.getenv("RAILWAY_ENVIRONMENT"):
    DATA_DIR = Path("/data")
    try:
        DATA_DIR.mkdir(parents=True, exist_ok=True)
    except OSError:
        # Temporary fallback if the Railway volume is not mounted.
        DATA_DIR = Path("/tmp")

    DEFAULT_DB_PATH = DATA_DIR / "dhanadisha.db"
else:
    DEFAULT_DB_PATH = BASE_DIR / "dhanadisha.db"

DATABASE_URL = os.getenv(
    "DATABASE_URL",
    f"sqlite:///{DEFAULT_DB_PATH.as_posix()}"
)

if DATABASE_URL.startswith("sqlite:///"):
    db_path = DATABASE_URL.replace("sqlite:///", "", 1)
    Path(db_path).parent.mkdir(parents=True, exist_ok=True)

connect_args = (
    {"check_same_thread": False}
    if DATABASE_URL.startswith("sqlite")
    else {}
)

engine = create_engine(
    DATABASE_URL,
    connect_args=connect_args,
    future=True
)

SessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine,
    future=True
)

Base = declarative_base()


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()