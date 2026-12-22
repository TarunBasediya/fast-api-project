from fastapi import APIRouter,status,HTTPException
from schemas.user import UserCreate,UserOut,UserPatch

router = APIRouter(prefix="/user",tags=["User"])
User_db = []
user_next_id=1

def find_user(user_id:int)->dict:
    for user in User_db:
        if user['id']==user_id:
            return user
    raise HTTPException(
        status_code=status.HTTP_404_NOT_FOUND,
        detail="User Not Found"
    )

@router.post("",response_model=UserOut,status_code=status.HTTP_201_CREATED)
def create_user(data:UserCreate):
    for user in User_db:
        if user["email"]==data.email:
            raise HTTPException(
                status_code=status.HTTP_409_CONFLICT,
                detail="Same email exist already"
            )
    global user_next_id
    user = {"id":user_next_id,**data.model_dump()}
    User_db.append(user)
    user_next_id +=1
    return user

@router.get("",response_model=list[UserOut])
def show_users():
    return User_db

@router.get("/{user_id}",response_model=UserOut)
def show_user_by_id(user_id:int):
    user = find_user(user_id)
    return user

