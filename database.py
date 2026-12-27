#Here we use FastAPI for doing this project and here i use the SQLALCHEMY for database that is store in the postgress sql of the local 
#here first we have to create an database in the pgadmin a new database that pgsql postgress=> create database if not exist testdb
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker,Declarative_Base

DATABASE_URL="postgressql://postgres@localhost/testdb"

engine=create_engine(DATABASE_URL)

SessionLocal=sessionmaker(bind=engine)

Base=Declarative_Base()
#This is all basically used for the database initial creation
