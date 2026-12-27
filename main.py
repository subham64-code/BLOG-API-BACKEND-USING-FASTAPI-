from fastapi import FastAPI,Depends,Status,Request,HTTPException,Depends
from database import Base,engine,SessionLocal
import models,schema
from auth import create_token,verify_token
app=FastAPI()
models.Base.metadata.create_all(bind=engine)
#Database Connected Successfully.

def get_db():
  db=SessionLocal()
  try:
    yield db
  finally:
    db.close
  @app.post('/login')
  def login():
    return {'access_token':create_token({'user':'admin'}),'token_type':bearer}

#create data
@app.post('/blog',response_model=schema.outputblog)
def add_data(blog:schema.inputblog,db:Session=Depends(get_db),user=Depends(verify_token)):
  new_blog=models.blog(title=blog.title,completed=blog.completed)
  db.add(new_blog)
  db.commit()
  db.refresh(new_blog)
  return new_blog
#get all the data without pagination
@app.get('/blog',response_model=list(schema.inputblog))
def get_all_data(user=Depends(verify_token),db:Session=Depends(get_db)):
  return db.query(models.blog).all()
#get data by id
@app.get('/blogs/{id}',response_model=schema.outputblog)
def get_data_by_id(id:int,db:Session=Depends(get_db),user=Depends(verify_token):
  d=db.query(models.blog).filter(models.blog.id==id).first()
  if not b:
    raise HTTPException(status_code=401,details='no data found or una uthorized id')
  return b


#update data
@app.put('/blogs/{id}',response_model=schema.outputblog)
def update_data_by_id(id:int,db:Session=Depends(get_db),user=Depends(verify_token):
  d=db.query(models.blog).filter(models.blog.id==id).first()
  if not b:
    raise HTTPException(status_code=401,details='no data found or una uthorized id')
  b.title=blog.title
  b.completed=blog.completed
  db.commit()
  return {'message':'data updated successfully','data':b}
  #delete api
@app.delete('/blogs/{id}',response_model=schema.outputblog)
def update_data_by_id(id:int,db:Session=Depends(get_db),user=Depends(verify_token):
  d=db.query(models.blog).filter(models.blog.id==id).first()
  if not b:
    raise HTTPException(status_code=401,details='no data found or una uthorized id')
  db.delete(b)
  db.commit()
  return {'message':'data deleted successfully'}

#patch api
@app.patch('/blogs/{id}',response_model=schema.outputblog)
def patch_data_by_id(id:int,db:Session=Depends(get_db),user=Depends(verify_token):
  d=db.query(models.blog).filter(models.blog.id==id).first()
  if not b:
    raise HTTPException(status_code=401,details='no data found or una uthorized id')
  s=blog[id]
  u=blog.model_dump(exclude_unset=True)
  s.update(u)
  return {'message':'data patched successfully'}




