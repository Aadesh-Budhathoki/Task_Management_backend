from src.tasks.dtos import TaskSchema
from sqlalchemy.orm import Session
from src.tasks.models import Taskmodel
from fastapi import HTTPException
from src.user.models import UserModel

def create_task(body:TaskSchema, db:Session, user:UserModel):
    data = body.model_dump()
    new_task = Taskmodel(title = data["title"], 
                         description = data["description"], 
                         is_completed = data["is_completed"],
                         user_id = user.id)
    
    db.add(new_task)
    db.commit()
    db.refresh(new_task)
    return new_task

def get_tasks(db:Session, user : UserModel):
    tasks = db.query(Taskmodel).filter(Taskmodel.user_id == user.id)
    return tasks

def get_one_task(task_id:int, db:Session, user : Taskmodel):
    one_task: Taskmodel = db.query(Taskmodel).get(task_id)
    if not one_task:
        raise HTTPException(404,detail= "Task ID is incorrect")
    
    if one_task.user_id != user.id:
        raise HTTPException(401,detail= "You can't see other tasks")
    return one_task

def update_task(body:TaskSchema, task_id:int, db: Session, user: UserModel):
    one_task:Taskmodel = db.query(Taskmodel).get(task_id)
    if not one_task:
        raise HTTPException(404,detail= "Task ID is incorrect")
    
    if one_task.user_id != user.id:
        raise HTTPException(401,detail= "You can't update other tasks")
    # one_task.title = body.title
    # one_task.description = body.description
    # one_task.is_completed = body.is_completed


    body = body.model_dump()
    for field, value in body.items():
        setattr(one_task, field, value)
    
    db.add(one_task)
    db.commit()
    db.refresh(one_task)
    return one_task


def delete_task(task_id:int, db:Session, user : Taskmodel):
    one_task:Taskmodel = db.query(Taskmodel).get(task_id)
    if not one_task:
        raise HTTPException(404,detail= "Task ID is incorrect")
    
    if one_task.user_id != user.id:
        raise HTTPException(401,detail= "You can't delete other tasks")
    
    db.delete(one_task)
    db.commit()
    
    return None