from fastapi import APIRouter, HTTPException, status, Depends
from schemas.task import TaskCreate,TaskOut,TaskPatch
import models
from database import get_db
from sqlalchemy.orm import Session
from sqlalchemy import select


router = APIRouter(prefix="/task",tags=["Task"])

task_db:list[dict] = []
next_id=1

def find_task(db : Session ,task_id: int) -> models.Task:
    task = db.get(models.Task,task_id)
    if task is None :
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Task not found",
        )
    return task
    

@router.post("",response_model=TaskOut, status_code=status.HTTP_201_CREATED)
def create_task(data:TaskCreate,db:Session = Depends(get_db)):
    task = models.Task(**data.model_dump())
    db.add(task)
    db.commit()
    db.refresh(task)
    return task


@router.get("", response_model=list[TaskOut])
def show_task(done:bool | None = None, db:Session = Depends(get_db)):
    stmt = select(models.Task)
    if done is not None:
        stmt = stmt.where(models.Task.done==done)
    return db.scalars(stmt).all()

@router.get("/{task_id}",response_model=TaskOut)
def show_task_by_id(task_id:int,db:Session=Depends(get_db)):
    return find_task(db,task_id)

@router.put("/{task_id}", response_model=TaskOut)
def replace_task(task_id: int, data: TaskCreate , db:Session=Depends(get_db)):
    task = find_task(db,task_id)
    task.title = data.title
    task.done = data.done
    db.commit()
    db.refresh(task)
    return task


@router.patch("/{task_id}", response_model=TaskOut)
def update_task(task_id: int, data: TaskPatch, db:Session=Depends(get_db)):
    task = find_task(db,task_id)
    for field , value in data.model_dump(exclude_unset=True).items():
        setattr(task, field,value)
    db.commit()
    db.refresh(task)
    return task


@router.delete("/{task_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_task(task_id: int,db:Session=Depends(get_db)):
    task = find_task(db,task_id)
    db.delete(task)
    db.commit()

        
