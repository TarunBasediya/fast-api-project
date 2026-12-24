from pydantic import BaseModel,Field,EmailStr

class UserCreate(BaseModel):
    name:str = Field(min_length=2,max_length=30)
    email:EmailStr 
    password:str = Field(min_length=8,max_length=30)

class UserOut(BaseModel):
    id:int
    name:str 
    email:str 

class UserPatch(BaseModel):
    name: str | None = Field(default=None, min_length=2, max_length=30)
    email: EmailStr | None = None
    password: str | None = Field(default=None, min_length=8, max_length=30)