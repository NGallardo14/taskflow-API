from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from app.database.base import Base
from app.models.task import Task

engine = create_engine("sqlite:///taskflow.db", echo=True, connect_args={"check_same_thread":False})
Base.metadata.create_all(engine)

SessionLocal = sessionmaker(engine, autocommit=False, autoflush=False)