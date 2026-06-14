from sqlalchemy import (
    Column,
    Integer,
    String,
    Text
)
from sqlalchemy.orm import declarative_base

Base = declarative_base()

class Job(Base):

    __tablename__ = "jobs"

    id = Column(Integer, primary_key=True)

    greenhouse_id = Column(Integer, unique=True)

    title = Column(String)

    location = Column(String)

    company = Column(String)

    url = Column(String)

    description = Column(Text)