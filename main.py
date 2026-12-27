from fastapi import FastAPI,Depends,Status,Request,HTTPException
from database import Base,engine
import models
app=FastAPI()
models.Base.metadata.create_all(bind=engine)
#Database Connected Successfully.
