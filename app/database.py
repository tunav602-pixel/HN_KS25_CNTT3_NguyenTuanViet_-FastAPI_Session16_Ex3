from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

URL = "mysql+pymysql://root:060207@127.0.0.1:3306/student_quanlity"

engine = create_engine(URL)
SessionLocal = sessionmaker(autoflush=False, bind=engine, expire_on_commit=False, autocommit=False)
Base = declarative_base()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()