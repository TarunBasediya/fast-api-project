from pydantic import BaseModel, Field, ConfigDict

class TaskCreate(BaseModel):
    title:str = Field(min_length=1,max_length=100)
    done:bool = False

class TaskPatch(BaseModel):
    title:str | None = Field(default=None,min_length=1,max_length=100)
    done:bool | None = None

class TaskOut(BaseModel):
    model_config= ConfigDict(from_attributes=True)
    id:int
    title:str
    done:bool

