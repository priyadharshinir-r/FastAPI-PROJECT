from pydantic import BaseModel
from app.models import User, Task


class UserBase(BaseModel):
    name: str
    email: str
    password: str

class UserCreate(UserBase):
    pass

class UserOut(BaseModel):
    user_id: int
    name: str
    email: str

    class Config:
        from_attributes = True

class TaskBase(BaseModel):
    title: str
    description: str = None
    status: str = "pending"

class TaskCreate(TaskBase):
    pass

class TaskOut(TaskBase):
    task_id: int
    user_id: int

    class Config:
        from_attributes = True
