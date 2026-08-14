from database import Base
from sqlalchemy.orm import Mapped,mapped_column, relationship
from datetime import datetime 
from sqlalchemy import Boolean , Integer , String , DateTime,func,Float,ForeignKey



class User(Base):

    __tablename__ = "users"


    id : Mapped[int] = mapped_column(Integer,primary_key = True,index = True)
    email : Mapped[str] = mapped_column(String, unique = True , nullable = True)
    password : Mapped[str] = mapped_column(String , nullable = False)
    created_at : Mapped[datetime] = mapped_column(
        Datetime(timezone = True),
        server_default = func.now() )
    expenses: Mapped[list["Expense"]] = relationship(
    "Expense",
    back_populates="owner")


class Expense(Base):
    id : Mapped[int] = mapped_column(Integer , primary_key = True , index = True)
    title : Mapped[str] = mapped_column(String, nullable = False)
    amount: Mapped[float] = mapped_column(Float , nullable = False)
    category :Mapped[str] = mapped_column(String , nullable = False)
    description : Mapped[str|None] = mapped_column(String , nullable = True)
    owner_id: Mapped[int] = mapped_column(
        ForeignKey("users.id"),
        nullable=False
    )

    created_at: Mapped[DateTime] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now()
    )

    owner: Mapped["User"] = relationship(
        "User",
        back_populates="expenses"
    )


