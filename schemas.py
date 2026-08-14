from pydantic import BaseModel


class ExpenseCreate(BaseModel):
    title:str
    amount:float
    description:str
    category:str
