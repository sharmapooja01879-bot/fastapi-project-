from sqlalchemy import create_engine,URL
from sqlalchemy.orm import sessionmaker, declarative_base

DATABASE_URL = URL.create(
    drivername="postgresql+psycopg",
    username="postgres",
    password="Pooja@123",
    host="localhost",
    port=5432,
    database="blogDB"
)
engine=create_engine(DATABASE_URL)

SessionLocal=sessionmaker(bind=engine)

Base=declarative_base()
