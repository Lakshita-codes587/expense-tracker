from fastapi import FastAPI,Depends,HTTPException
from database import engine,get_db,SessionLocal
from model import Base,Expense
from sqlalchemy import select,delete
from sqlalchemy.orm import Session

from schemas import ExpenseCreate

app = FastAPI()

Base.metadata.create_all(bind = engine)

@app.get("/")
def home():

    return {"welcome": "n"}



@app.post("/create")
def create_post(expensecreate: ExpenseCreate , db: Session = Depends(get_db)  ):
    new_expense = Expense(title = expensecreate.title , amount = expensecreate.amount, description =expensecreate.description,category = expensecreate.category )
    db.add(new_expense)
    db.commit()
    db.refresh(new_expense)
    return {"msg":"expense is added"}

@app.get("/get/{id}")
def get_by_id(id : int , db:Session = Depends(get_db) ):
    result = db.execute(select(Expense).where(Expense.id == id))
    expense = result.scalar_one_or_none()

    if expense == None:
        raise HTTPException(status_code=404 , detail = f"post with id : {id} not found")


    return {"msg": expense}


@app.put("/update/{id}")
def update_post(id:int, expenses: ExpenseCreate , db:Session = Depends(get_db) ):
    result = db.execute(select(Expense).where(Expense.id == id))
    exp = result.scalar_one_or_none()

    if exp == None:
        raise HTTPException(status_code=404 , detail = f"post id : {id} not available ")

    exp.title = expenses.title
    exp.amount = expenses.amount
    exp.description = expenses.description
    exp.category = expenses.category

    db.commit()
    db.refresh(exp)

    return {'msg':exp}

@app.delete("/delete/{id}")
def delete_post(id:int , db : Session = Depends(get_db)):
    result = db.execute(select(Expense).where(Expense.id == id))
    exps = result.scalar_one_or_none()


    db.execute(delete(Expense).where(Expense.id == id))

    db.commit()

    return {"msg": "post deleted"}