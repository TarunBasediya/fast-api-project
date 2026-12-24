from fastapi import APIRouter,status,HTTPException, Depends
from schemas.user import UserCreate,UserOut,UserPatch

import models
from database import get_db
from sqlalchemy.orm import Session
from sqlalchemy import select

router = APIRouter(prefix="/user",tags=["User"])

def find_user(db:Session, user_id:int)->models.User:
    user = db.get(models.User,user_id)
    if user is None:
        raise HTTPException(
        status_code=status.HTTP_404_NOT_FOUND,
        detail="User Not Found"
        )
    return user


def find_user_by_email(db:Session, email:str) -> models.User | None:
    return db.scalars(select(models.User).where(models.User.email == email)).first()

@router.post("",response_model=UserOut,status_code=status.HTTP_201_CREATED)
def create_user(data:UserCreate,db:Session=Depends(get_db)):
    user = find_user_by_email(db, data.email)
    if user:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="Email Already exist"
        )    
    user = models.User(**data.model_dump())
    db.add(user)
    db.commit()
    db.refresh(user)
    return user


@router.get("",response_model=list[UserOut])
def show_users(db:Session=Depends(get_db)):
    stut = select(models.User)
    return db.scalars(stut).all()

@router.get("/{user_id}",response_model=UserOut)
def show_user_by_id(user_id:int,db:Session=Depends(get_db)):
    return find_user(db,user_id)
  

@router.put("/{user_id}",response_model=UserOut)
def update_all_field(user_id:int,data:UserCreate,db:Session=Depends(get_db)):
    user = find_user(db,user_id)
    user.name = data.name
    user.email = data.email
    user.password = data.password
    db.commit()
    db.refresh(user)
    return user

@router.patch("/{user_id}",response_model=UserOut)
def update_few_fields(user_id:int, data:UserPatch,db:Session=Depends(get_db)):
    if data.email:
        existing = find_user_by_email(db, data.email)
        if existing and existing.id != user_id:
            raise HTTPException(status_code=409, detail="Email Already exist")
    user = find_user(db,user_id)
    for field,value in data.model_dump(exclude_unset=True).items():
        setattr(user, field,value)
    db.commit()
    db.refresh(user)
    return user

@router.delete("/{user_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_user(user_id:int,db:Session=Depends(get_db)):
    user = find_user(db,user_id)
    db.delete(user)
    db.commit()
