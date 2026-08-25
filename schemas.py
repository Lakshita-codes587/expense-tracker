from pydantic import BaseModel,ConfigDict,EmailStr
from datetime import datetime


class ExpenseCreate(BaseModel):
    title:str
    amount:float
    description:str
    category:str



class ExpenseResponse(BaseModel):
    id : int 
    title:str
    amount:float
    description:str
    category:str

    model_config = ConfigDict(
        from_attributes=True
    )



class Userdetail(BaseModel):
    email : EmailStr
    password : str
     


class UserResponse(BaseModel):
    email: EmailStr
    created_at : datetime



    model_config = ConfigDict(
        from_attributes = True
    )