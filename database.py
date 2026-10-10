## database.py
from sqlalchemy.ext.asyncio import AsyncSession, async_sessionmaker, create_async_engine
from sqlalchemy.orm import DeclarativeBase


SQLALCHEMY_DATABASE_URL = "sqlite+aiosqlite:///./blog.db"

engine = create_async_engine(
    SQLALCHEMY_DATABASE_URL,
    connect_args={"check_same_thread": False},
)

SessionLocal = async_sessionmaker(
    engine,
    class_=AsyncSession,
    expire_on_commit=False,
)


class Base(DeclarativeBase):
    pass


async def get_db():
    async with SessionLocal() as session:
        yield session


# Remember:
# create_engine → connects SQLAlchemy to the database
# SessionLocal  → creates database sessions
# Base          → parent class for our database models
# get_db()      → gives a database session to FastAPI
# with          → automatically closes the session
# yield db      → provides the session to the API route
#
# Overall:
# FastAPI → SQLAlchemy → SQLite (blog.db)