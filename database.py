## database.py imports (async)
from sqlalchemy.ext.asyncio import AsyncSession, async_sessionmaker, create_async_engine
from sqlalchemy.orm import DeclarativeBase

SQLALCHEMY_DATABASE_URL = "sqlite+aiosqlite:///./blog.db" # ./-> current directory, blog.db-> file name

engine = create_async_engine(
    SQLALCHEMY_DATABASE_URL,
    connect_args={"check_same_thread": False},
)

AsyncSessionLocal = async_sessionmaker(
    engine,
    class_=AsyncSession,
    expire_on_commit=False,
)


class Base(DeclarativeBase):
    pass


async def get_db(): # Dependency Injection to get a database session and it will clean up the session after the request is done
    async with AsyncSessionLocal() as session:
        yield session # yield is used to return a value from a generator function and pause the function's execution, allowing it to be resumed later. In this case, it returns the database session object (session) to the caller, which can then use it to interact with the database. After the caller is done using the session, the function will resume and clean up the session by closing it.