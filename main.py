from fastapi import FastAPI,Depends,HTTPException,status
from database import engine,get_db,SessionLocal
from model import Base,Expense,User
from sqlalchemy import select,delete
from sqlalchemy.orm import Session
from oath2 import get_current_user
from auth import router as auth_router


from schemas import ExpenseCreate,ExpenseResponse,Userdetail,UserResponse
from security import hash_password

app = FastAPI()
app.include_router(auth_router)
Base.metadata.create_all(bind = engine)
print(Base.metadata.tables.keys())

@app.get("/")
def home():

    return {"welcome": "n"}



@app.post("/create")
def create_post(expensecreate: ExpenseCreate ,users_id: int = Depends(get_current_user), db: Session = Depends(get_db)  ):
    new_expense = Expense(title = expensecreate.title , amount = expensecreate.amount, description =expensecreate.description,category = expensecreate.category,user_id=users_id )
    db.add(new_expense)
    db.commit()
    db.refresh(new_expense)
    print(users_id)
    return {"msg":"expense is added"}

@app.get("/get/{id}")
def get_by_id(id : int , db:Session = Depends(get_db) ):
    result = db.execute(select(Expense).where(Expense.id == id))
    expense = result.scalar_one_or_none()

    if expense == None:
        raise HTTPException(status_code=404 , detail = f"post with id : {id} not found")


    return {"msg": expense}


@app.put("/update/{id}" , response_model =  ExpenseResponse)
def update_post(id:int, expenses: ExpenseCreate  ,db:Session = Depends(get_db) ):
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

    return exp

@app.delete("/delete/{id}")
def delete_post(id:int , db : Session = Depends(get_db)):
    result = db.execute(select(Expense).where(Expense.id == id))
    exps = result.scalar_one_or_none()


    db.execute(delete(Expense).where(Expense.id == id))

    db.commit()

    return {"msg": "post deleted"}



@app.post("/register",status_code= status.HTTP_201_CREATED , response_model= UserResponse)
def User_register( user : Userdetail ,db : Session = Depends(get_db)):

    
    new_user = User(email = user.email,
    password = hash_password(user.password))

    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    return new_user
