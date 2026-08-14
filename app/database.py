from sqlalchemy import create_engine
from sqlalchemy.orm import declarative_base , sessionmaker

DARABASE_URL = "postgresql+psycopg2://postgres:lakshi%40.123@localhost/expense_tracker"

engine = create_engine(DATABASE_URL)

SessionLocal = sessionmaker(bind = engine , auto= False )

Base = declarative_base()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
