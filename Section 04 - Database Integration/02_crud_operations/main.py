from database import engine, SessionLocal, Base
from sqlalchemy.orm import Session
from fastapi import Depends, FastAPI
import models
from schemas import UserCreate, UserResponse

models.Base.metadata.create_all(bind=engine)
app = FastAPI()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
