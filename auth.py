import jwt
from jwt.exceptions import InvalidTokenError
from datetime import datetime,timedelta,timezone
from fastapi import FastAPI,HTTPException,Depends
from fastapi.security import OAuth2PasswordBearer


SECRET_KEY="mysecreeeeeeeeeeeeeeeeeeeeeeet"
ALGORITHM="HS256"
ACCESS_TOKEN_EXPRE=30

oauth2_schema=OAuth2PasswordBearer(tokenUrl="login")


# create token
def create_token(data:dict):
    to_encode=data.copy()
    expire=datetime.now(timezone.utc)+timedelta(minutes=ACCESS_TOKEN_EXPRE)
    to_encode.update({"exp":expire})
    return jwt.encode(to_encode,SECRET_KEY,algorithm=ALGORITHM)


def verify_token(token:str=Depends(oauth2_schema)):
    try:
        payload=jwt.decode(token,SECRET_KEY,algorithms=ALGORITHM)
        return payload
    except InvalidTokenError:
        raise HTTPException(status_code=401,
                            detail="invalid or expired token")