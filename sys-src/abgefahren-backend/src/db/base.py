from sqlmodel import SQLModel, create_engine, Session
from db.config import DATABASE_URL
import pymysql
import re

def ensure_database_exists():
    match = re.match(r"mysql\+pymysql://([^:]+):([^@]+)@([^:/]+)(?::(\d+))?/([^/?]+)", DATABASE_URL)
    if match:
        user, password, host, port, db_name = match.groups()
        port = int(port) if port else 3306
        conn = pymysql.connect(
            host=host,
            port=port,
            user=user,
            password=password,
            autocommit=True
        )
        try:
            with conn.cursor() as cursor:
                cursor.execute(f"CREATE DATABASE IF NOT EXISTS {db_name}")
        finally:
            conn.close()

engine = create_engine(
    DATABASE_URL,
    connect_args={"check_same_thread": False} if "sqlite" in DATABASE_URL else {}
)

def init_db():
    if "sqlite" not in DATABASE_URL:
        try:
            ensure_database_exists()
        except Exception:
            pass
    SQLModel.metadata.create_all(bind=engine)

def get_session():
    with Session(engine) as session:
        yield session
