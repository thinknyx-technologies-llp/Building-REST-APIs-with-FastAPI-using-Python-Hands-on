from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

class User(BaseModel):
    name: str
    email: str
    age: int

@app.post("/users")
def create_user(user: User):
    return {
        "message": "User created",
        "user": {
            "name": user.name,
            "email": user.email,
            "age": user.age
        }
    }
