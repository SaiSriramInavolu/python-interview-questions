# from fastapi import FastAPI
 
# app = FastAPI()

# @app.get('/')
# def home():
#     return {"message": "You are in Home Page!"}

# @app.get('/users/{user_id}')
# def retireve_data(user_id : int,content="Hello User!"):
#     return {"user_id": user_id, "status" : "Successfully Retrieved the data!", "Content": content}

# @app.post('/users/{user_id}')
# def post_data(user_id:int,content="Add this content!"):
#     return {"user_id":user_id, "status":"Successfully Created the data", "content":content}

# @app.delete('/users/{user_id}')
# def delete_data(user_id:int):
#     return {"user_id":user_id,"status":"Successfully deleted the resource"}

# @app.put('/users/{user_id}')
# def create_or_insert


from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

class User(BaseModel):
    name: str
    email: str

users = {}


@app.get("/")  
def read_root():
    return {"message": "Welcome to FastAPI!"}

@app.post("/users/{user_id}") 
def create_user(user_id: int, user: User):
    users[user_id] = user.model_dump()
    return {"msg": "User created", "user": users[user_id]}

@app.get("/users/{user_id}")
def read_user(user_id: int):
    return users.get(user_id, {"error": "User not found"})

@app.put("/users/{user_id}")
def update_user(user_id: int, user: User):
    users[user_id] = user.model_dump()
    return {"msg": "User updated", "user": users[user_id]}

@app.patch("/users/{user_id}")
def patch_user(user_id: int, user: User):
    if user_id not in users:
        return {"error": "User not found"}
    users[user_id].update(user.model_dump(exclude_unset=True))
    return {"msg": "User partially updated", "user": users[user_id]}

@app.delete("/users/{user_id}")
def delete_user(user_id: int):
    return users.pop(user_id, {"error": "User not found"})


