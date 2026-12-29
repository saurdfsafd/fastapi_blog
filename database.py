from sqlalchemy import create_engine
from sqlalchemy.orm import DeclarativeBase, sessionmaker

SQLALCHEMY_DATABASE_URL = "sqlite:///./blog.db" # ./-> current directory, blog.db-> file name

engine = create_engine(
    SQLALCHEMY_DATABASE_URL,
    connect_args={"check_same_thread": False},
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)


class Base(DeclarativeBase):
    pass


def get_db(): # Dependency Injection to get a database session and it will clean up the session after the request is done
    with SessionLocal() as db:
        yield db # yeild is used to return a value from a generator function and pause the function's execution, allowing it to be resumed later. In this case, it returns the database session object (db) to the caller, which can then use it to interact with the database. After the caller is done using the session, the function will resume and clean up the session by closing it.