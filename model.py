from sqlalchemy.orm import Mapped , mapped_column
from sqlalchemy import String , Float , DateTime , func
from datetime import datetime
from database import Base


class Expense(Base):
    __tablename__ = "expenses"

    id : Mapped[int] = mapped_column(primary_key = True)
    title : Mapped[str] = mapped_column(String , nullable = False)
    amount : Mapped[float] = mapped_column(Float , nullable = False)
    category : Mapped[str]= mapped_column(String , nullable = False)
    description : Mapped[str|None] = mapped_column(String , nullable = True)



class User(Base):
    __tablename__ = "User"

    email : Mapped[str] = mapped_column(String , nullable = False, unique = True )
    id : Mapped[int] = mapped_column(primary_key = True)
    created_at : Mapped[datetime] = mapped_column(DateTime(timezone = True),server_default = func.now())
    password : Mapped[str] = mapped_column(String , nullable = False )