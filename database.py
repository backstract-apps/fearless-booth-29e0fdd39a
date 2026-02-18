

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

engine = create_engine(
     "sqlite+libsql:///embedded.db",
     connect_args={
         "sync_url": "libsql://coll-74a77bd65fc843a8b54191e8a6113937-mayson.aws-ap-south-1.turso.io",
         "auth_token": "eyJhbGciOiJFZERTQSIsInR5cCI6IkpXVCJ9.eyJpYXQiOjE3NzE0MDMzNjEsInAiOnsicm9hIjp7Im5zIjpbImI5ZjViZGQ4LTA4OTktNDJhNS05MmRhLTM2MWVkMjQxODZkZiJdfSwicnciOnsibnMiOlsiYjlmNWJkZDgtMDg5OS00MmE1LTkyZGEtMzYxZWQyNDE4NmRmIl19fSwicmlkIjoiZTNiZjhlOWUtNjliYS00YTYyLTg0ZmUtYmIwYTQyYzIxMGY2In0.w4P2W-jtbD29FIrdLKI1EmPZgc1g5Uoq5BHu4Myryx48w9t4-ncFopc30qULwE9s8aXskqPO1nx75Ht8uZTMAg",
     },
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine, expire_on_commit=False)
Base = declarative_base()

