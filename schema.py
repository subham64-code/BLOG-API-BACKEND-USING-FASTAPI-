from pydantic import BaseModel

#inputed data

class createblog(BaseModel):
  title:str
  completed:str
#outputed data
class showblog(BaseModel):
  id:int
  title:str
  completed:str
class congif:
  from_attributes=True
