from sqlalchemy.orm import Mapped , mapped_column
from sqlalchemy import String , Float
from database import Base


class Expense(Base):
    __tablename__ = "expenses"

    id : Mapped[int] = mapped_column(primary_key = True)
    title : Mapped[str] = mapped_column(String , nullable = False)
    amount : Mapped[float] = mapped_column(Float , nullable = False)
    category : Mapped[str]= mapped_column(String , nullable = False)
    description : Mapped[str|None] = mapped_column(String , nullable = True)

    
