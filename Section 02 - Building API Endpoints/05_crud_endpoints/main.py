from fastapi import FastAPI
from pydantic import BaseModel, EmailStr
import random

app = FastAPI()

users_db = {}

class UserDataType(BaseModel):
    name: str
    email: EmailStr
    age: int

@app.get("/users")
def get_all_users():
    return users_db

@app.get("/users/{user_id}")
def get_specific_user(user_id: int):
    user = users_db.get(user_id)
    if not user:
        return {"error": "User not found"}
    return user

@app.post("/users/")
def create_user(user_data: UserDataType):
    user_id = random.randint(1000, 9999)
    while user_id in users_db:
        user_id = random.randint(1000, 9999)
    users_db[user_id] = user_data
    return {
        "message": "User created successfully",
        "user_id": user_id,
        "user_data": user_data
    }

@app.put("/users/{user_id}")
def update_user(user_id: int, user_data: UserDataType):
    if user_id not in users_db:
        return {"error": "User does not exist"}
    users_db[user_id] = user_data
    return {
        "message": "User updated successfully",
        "user_id": user_id,
        "user_data": user_data
    }

@app.delete("/users/{user_id}")
def delete_user(user_id: int):
    if user_id not in users_db:
        return {"error": "User does not exist"}
    del users_db[user_id]
    return {"message": "User deleted successfully"}
