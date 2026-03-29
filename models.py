from sqlalchemy import Column, Integer, String, column
from database import Base

class Task(Base):
    __tablename__ = "tasks"
    id = Column(Integer,primary_key=True,index=True,autoincrement=True)
    title = Column(String(255),nullable=False)