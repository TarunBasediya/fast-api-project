from fastapi import APIRouter, HTTPException, status
from schemas.task import TaskCreate,TaskOut,TaskPatch

router = APIRouter(prefix="/task",tags=["Task"])

task_db:list[dict] = []
next_id=1

def find_task(task_id: int) -> dict:
    for task in task_db:
        if task["id"] == task_id:
            return task
    raise HTTPException(
        status_code=status.HTTP_404_NOT_FOUND,
        detail="Task not found",
    )

@router.post("",response_model=TaskOut, status_code=status.HTTP_201_CREATED)
def create_task(data:TaskCreate):
    global next_id
    task = {"id":next_id,**data.model_dump()}
    task_db.append(task)
    next_id +=1
    return task


@router.get("", response_model=list[TaskOut])
def show_task(done:bool | None = None):
    if done is None:
        return task_db
    return [t for t in task_db if t["done"]==done]

@router.get("/{task_id}",response_model=TaskOut)
def show_task_by_id(task_id:int):
    return find_task(task_id)

@router.put("/{task_id}", response_model=TaskOut)
def replace_task(task_id: int, data: TaskCreate):
    task = find_task(task_id)
    task["title"] = data.title
    task["done"] = data.done
    return task


@router.patch("/{task_id}", response_model=TaskOut)
def update_task(task_id: int, data: TaskPatch):
    task = find_task(task_id)
    task.update(data.model_dump(exclude_unset=True))
    return task


@router.delete("/{task_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_task(task_id: int):
    task = find_task(task_id)
    task_db.remove(task)
        
