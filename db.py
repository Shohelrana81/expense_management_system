from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

DATABASE_URL = "postgresql+psycopg2://expense_db_6a1d_user:TsZ4H6uhbRf1c5P3NEi7olqDoa8qFx0f@dpg-dceh0f6k1f9s73a9mqg0-a.ohio-postgres.render.com/expense_db_6a1d"
engine = create_engine(DATABASE_URL)
session_local = sessionmaker(autocommit=False, autoflush=False, bind=engine)
base = declarative_base()