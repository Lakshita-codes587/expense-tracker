from datetime import datetime , timedelta,timezone
from jose import jwt , JWTError

SECRET_KEY = "5f5c3e7a8b9d2c1e6f4a7b3d9e8c2f1a"
ALGORITHM = "HS256"
ACCESS_TOKEN_EXPIRE_MINUTE = 10

def create_access_token(data: dict):
    to_encode = data.copy()
    expire = datetime.now(timezone.utc)+timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTE)
    to_encode.update({"exp":expire})
    encoded_jwt = jwt.encode(to_encode,SECRET_KEY,algorithm=ALGORITHM)
    return encoded_jwt
