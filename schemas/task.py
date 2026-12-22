from pydantic import BaseModel, Field

class TaskCreate(BaseModel):
    title:str = Field(min_length=1,max_length=100)
    done:bool = False

class TaskPatch(BaseModel):
    title:str | None = Field(default=None,min_length=1,max_length=100)
    done:bool | None = None

class TaskOut(BaseModel):
    id:int
    title:str
    done:bool

