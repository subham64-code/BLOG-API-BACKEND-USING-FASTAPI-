from sqlalchemy import Column,String,Integer
from database import Base

class Blog(Base):
  __tablename__='blog'
  id=Column(Integer,primary_key=True,index=True)
  title=Column(String)
  completed=Column(String)
  
#This is basically used for the creating the models in the database means creating the table name with there respective columns ..etc
