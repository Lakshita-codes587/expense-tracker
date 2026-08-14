from fastapi import FastAPI,Depends
from database import engine,get_db
from model import Base,Expense
from schemas import ExpenseCreate

app = FastAPI()

Base.metadata.create_all(bind = engine)

@app.get("/")
def home():

    return {"welcome": "nsnxkj"}



@app.post("/create")
def create_post(expensecreate: ExpenseCreate , db: Session = Depends(get_db)  ):
    new_expense = Expense(title = expensecreate.title , amount = expensecreate.amount, description =expensecreate.description,category = expensecreate.category )
    db.add(new_expense)
    db.commit()
    db.refresh(new_expense)
    return {"msg":"expense is added"}