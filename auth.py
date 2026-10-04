from schemas import Userdetail
from model import User
from security import verify_password
from database import get_db
from sqlalchemy.orm import Session
from fastapi import HTTPException , Depends , status
from sqlalchemy import Select
from fastapi import APIRouter
from oath2 import create_access_token
router = APIRouter()

@router.post("/login")

def login(user : Userdetail , db : Session = Depends(get_db)):
    result = db.execute(Select(User).where(User.email == user.email))
    user_verify = result.scalar_one_or_none()



    if not user_verify :
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail = f"INVALID EMAIL")



    if not verify_password( user.password , user_verify.password):
        raise HTTPException(status_code = status.HTTP_404_NOT_FOUND, detail = f"invalid password try again")


    token = create_access_token({"user_id" : user_verify.id})



    return {"access_token" : token , "token_type" : "bearer"}



    