from fastapi import FastAPI,Depends,Status,Request,HTTPException
from database import Base,engine,SessionLocal
import models
app=FastAPI()
models.Base.metadata.create_all(bind=engine)
#Database Connected Successfully.

def get_db():
  db=SessionLocal()
  try:
    yield db
  finally:
    db.close

