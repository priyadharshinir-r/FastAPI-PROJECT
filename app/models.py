from app.database import Base
from sqlalchemy import *
from sqlalchemy.orm import relationship

class User(Base):
    __tablename__ = "user"
    user_id = Column(Integer, primary_key=True, index=True)
    name = Column(String(50))
    email = Column(String(100), unique=True)
    password = Column(String(255))

class Task(Base):
    __tablename__ = "task"
    task_id = Column(Integer, primary_key=True, index=True)
    title = Column(String(50))
    description = Column(String(255))
    status = Column(String(20))
    user_id = Column(Integer, ForeignKey("user.user_id"))
