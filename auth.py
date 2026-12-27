from jose import jwt,JWTError
from datetime import datetime,timezone,timedelta
from fastapi import HTTPException
from fastapi.security import OAuth2PasswordBearer

SECRET_KEY="mysecret"
ALGORITHM="HS256"
ACCESS_TOKEN_EXPIRE_MINUTES=30

oauth2_schema=OAuth2PasswordBearer(token_url='login')

def create_token(data:dict):
  to_encode=data.copy()
  expire=datetime.now(timezone.utc)+timedelta(Minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
  to_encode.update({'exp':expire})
  return jwt.encode(to_encode,SECRET_KEY,algorithm=ALGORITHM)
def verify_token(token:str=Depends(oauth2_schema)):
  try:
    payload=jwt.decode(token,SECRET_KEY,algorithm=[ALGORITHM)]
    return payload
  except JWTError:
    raise HTTPException{status_code=400,details='invalid token'}
