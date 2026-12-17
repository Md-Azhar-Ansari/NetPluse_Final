from collections.abc import Iterator
import os

from sqlalchemy import create_engine, inspect
from sqlalchemy.orm import DeclarativeBase, Session, sessionmaker
from dotenv import load_dotenv


load_dotenv()


class Base(DeclarativeBase):
    pass


DATABASE_URL = os.getenv("DATABASE_URL", "sqlite:///./netpulse.db")
connect_args = {"check_same_thread": False} if DATABASE_URL.startswith("sqlite:") else {}
engine = create_engine(DATABASE_URL, connect_args=connect_args, pool_pre_ping=True)
SessionLocal = sessionmaker(bind=engine)


def ensure_device_location_column() -> None:
    with engine.begin() as connection:
        if "devices" not in inspect(connection).get_table_names():
            return
        columns = {
            column["name"] for column in inspect(connection).get_columns("devices")
        }
        if "location" not in columns:
            connection.exec_driver_sql(
                "ALTER TABLE devices ADD COLUMN location VARCHAR NOT NULL "
                "DEFAULT 'Unspecified'"
            )


def get_session() -> Iterator[Session]:
    session = SessionLocal()
    try:
        yield session
        session.commit()
    except BaseException:
        session.rollback()
        raise
    finally:
        session.close()
