from datetime import datetime , timedelta,timezone
from jose import jwt , JWTError
from schemas import TokenData
from fastapi import Depends, HTTPException,status
from fastapi.security import OAuth2PasswordBearer


oauth2_scheme = OAuth2PasswordBearer(tokenUrl="login")

SECRET_KEY = "5f5c3e7a8b9d2c1e6f4a7b3d9e8c2f1a"
ALGORITHM = "HS256"
ACCESS_TOKEN_EXPIRE_MINUTE = 10

def create_access_token(data: dict):
    to_encode = data.copy()
    expire = datetime.now(timezone.utc)+timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTE)
    to_encode.update({"exp":expire})
    encoded_jwt = jwt.encode(to_encode,SECRET_KEY,algorithm=ALGORITHM)
    return encoded_jwt



def verify_access_token(token:str , credential_exception):

    try:
        payload = jwt.decode(token, SECRET_KEY,algorithms=[ALGORITHM])

        user_id = payload.get("user_id")


        if user_id is None:
            raise credential_exception

        token_data = TokenData(user_id = user_id)
        return token_data


    except JWTError:
        raise credential_exception



def get_current_user(token:str = Depends(oauth2_scheme)):
    credential_exception = HTTPException(status_code=status.HTTP_401_UNAUTHORIZED,detail = 'invalid', headers={"www-authenticate": "bearer"})
    token_data = verify_access_token(token , credential_exception)
    return token_data.user_id
        