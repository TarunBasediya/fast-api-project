from fastapi import FastAPI

import models
from database import Base,engine
from routers import tasks,users

Base.metadata.create_all(bind=engine)

app = FastAPI(title="Learning API", version="1.0")
app.include_router(tasks.router)
app.include_router(users.router)
@app.get("/")
def home():
    return {"message": "API is running"}

# class User(BaseModel):
#     name: str = Field(min_length=2,max_length=20)
#     age: int = Field(ge=18, le=100)
#     email:EmailStr
#     city: str | None = None

# class Product(BaseModel):
#     name:str
#     price:float = Field(gt=0)
#     quantity:int = Field(default=1,ge=0)
#     description:str| None = None

# class TaskCreate(BaseModel):
#     title: str = Field(min_length=1, max_length=100)
#     done: bool = False


# class TaskPatch(BaseModel):
#     title: str | None = Field(default=None, min_length=1, max_length=100)
#     done: bool | None = None





# @app.get("/")
# def getVal():
#     return "Hello"

# @app.get("/menu")
# def giveVal():
#     return {"items": ["Pizza", "Burger", "Pasta"]}

# @app.get("/about")
# def get_about():
#     return {"name": "Tarun", "course": "FastAPI Crash Course"}


# @app.get("/offers")
# def get_offers():
#     return {
#         "offers": [
#             {"name": "Buy 1 Get 1", "discount": "50%"},
#             {"name": "Festive Deal", "discount": "20%"},
#         ]
#     }

# @app.get("/products/{id}")
# def get_product_id(id:int):
#     return {
#         "Product Id":id
#     }

# products = ["phone", "laptop", "headphone", "charger"]
# # pro_id= random.random(100,999)


# @app.get("/search")
# def search_products(keyword: str | None = None, limit: int = 10):
#     result = products

#     if keyword:
#         result = [p for p in result if keyword.lower() in p]

#     return {"results": result[:limit]}

# students = [
#     {"id": 1, "name": "Aarav", "city": "Bengaluru"},
#     {"id": 2, "name": "Priya", "city": "Pune"},
#     {"id": 3, "name": "Rohan", "city": "Delhi"},
#     {"id": 4, "name": "Ananya", "city": "Pune"},
#     {"id": 5, "name": "Ananta", "city": "Mumbai"}
# ]

# @app.get("/students")
# def show_display(city:str | None = None,limit:int=10):
#     if city:
#         res = [p for p in students if city.lower() in p["city"].lower()]
#         return res[:limit]
#     return students[:limit]

# @app.get("/students/{student_id}")
# def get_student(student_id: int):
#     for student in students:
#         if student["id"] == student_id:
#             return student         

#     return {"error": "Student not found"}   

# #POST API
# @app.post("/sign-up")
# def signUp(req:User):
#     data = req.model_dump()
#     return {"message": "Signup successful", "user": data}

# prolist=[]
# @app.post("/products")
# def update_products(prod:Product):
#     products_list=prod.model_dump()
#     prolist.append(products_list)
#     return {"message":"Product Added","product":products_list}

# @app.get("/products")
# def show_prod_list():
#     return prolist

# Task=[]
# next_id=1

# @app.post("/task",status_code=status.HTTP_201_CREATED)
# def create_task(req:TaskCreate):
#     global next_id
#     task={"id": next_id, **req.model_dump()}
#     Task.append(task)
#     next_id+=1
#     return task

# @app.get("/task")
# def show_tasks(done:bool|None = None):
#     if done is None:
#         return Task
#     return [t for t in Task if t["done"]==done]

# def find_task(task_id)->dict:
#     for task in Task:
#         if task["id"] == task_id:
#             return task 
#     raise HTTPException(
#         status_code=status.HTTP_404_NOT_FOUND,
#         detail="Task not found",
#     )

# @app.get("/task/{task_id}")
# def show_task_by_id(task_id:int):
#     res= find_task(task_id)
#     return res

# @app.put("/task/{task_id}")
# def update_task(task_id:int,data:TaskPatch):
#     if task_id is None:
#         return "Enter valid task id"
#     for task in Task:
#         print(task)
#         print(task_id)
#         print(type(data))
#         if task_id==task["id"]:
#             task["title"]=data.title
#             task["done"]=data.done
#             return {"message":"Updated Successfully","data":task}
     

# @app.patch("/task/{task_id}")
# def update_few_fields(task_id:int,data:TaskPatch):
#     task=find_task(task_id)
#     task.update(data.model_dump(exclude_unset=True))
#     return task

# @app.delete("/task/{task_id}",status_code=status.HTTP_204_NO_CONTENT)
# def delete_task(task_id:int):
#     task = find_task(task_id)
#     Task.remove(task)

# class ITEMS(BaseModel):
#     title:str

# Items=[]

# def find_item(item_id:int)->dict:
#     print(item_id)
#     for item in Items:
#         print(item)
#         print(item["id"])
#         if item["id"]==item_id:
#             return item
#     raise HTTPException(
#             status_code=status.HTTP_404_NOT_FOUND,
#             detail="Item not found"
#         )

# @app.get("/items")
# def show_items():
#     return Items

# @app.get("/items/{item_id}")
# def show_items_by_id(item_id:int):
#     item = find_item(item_id)
#     return item

# @app.post("/items",status_code=status.HTTP_201_CREATED)
# def create_item(req:ITEMS):
#     item= {"id":random.randint(100, 999), **req.model_dump()}
#     for i in Items:
#         if i["title"]==req.title:
#             raise HTTPException(
#                 status_code=status.HTTP_409_CONFLICT,
#                 detail="Item Already Exist with same name"
#             )
#     Items.append(item)
#     return item


# @app.put("/items/{item_id}")
# def update_item(item_id:int,req:ITEMS):
#     item = find_item(item_id)
#     item["title"]=req.title
#     return item

# @app.delete("/items/{item_id}",status_code=status.HTTP_204_NO_CONTENT)
# def del_item(item_id:int):
#     item= find_item(item_id)
#     Items.remove(item)
    
