from sqlalchemy.orm import Session
from . import models,schemas
from passlib.hash import bcrypt


#user
def create_user(db:Session,user:schemas.UserCreate):
    hashed_password = bcrypt.hash(user.password)
    db_user = models.User(
        name=user.name,
        email=user.email,
        password=hashed_password
    )
    db.add(db_user)
    db.commit()
    return db_user

def get_user_by_email(db:Session,email:str):
    return db.query(models.User).filter(models.User.email == email).first()

#task
def create_task(db:Session,task:schemas.TaskCreate,user_id:int):
    db_task = models.Task(
        title=task.title,
        description=task.description,
        status=task.status,
        user_id=user_id
    )
    db.add(db_task)
    db.commit()
    return db_task

def get_tasks(db: Session, user_id: int):
    return db.query(models.Task).filter(models.Task.user_id == user_id).all()

def get_task(db: Session, task_id: int, user_id: int):
    return db.query(models.Task).filter(models.Task.task_id == task_id, models.Task.user_id == user_id).first()

def update_task(db: Session, task_id: int, user_id: int, task: schemas.TaskCreate):
    db_task = get_task(db, task_id, user_id)
    if db_task:
        db_task.title = task.title
        db_task.description = task.description
        db_task.status = task.status
        db.commit()
    return db_task

def delete_task(db: Session, task_id: int, user_id: int):
    db_task = get_task(db, task_id, user_id)
    if db_task:
        db.delete(db_task)
        db.commit()
    return db_task
    