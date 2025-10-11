from enum import auto
from multiprocessing import synchronize
from fastapi.middleware.cors import CORSMiddleware

from warnings import deprecated
from fastapi import Depends, FastAPI, HTTPException,Response,status
import models ,utils
from models import Post
from http import HTTPStatus
from database import engine,SessionLocal,get_db
from sqlalchemy.orm import Session
import schemas
import psycopg2
from psycopg2.extras import RealDictCursor
from passlib.context import CryptContext
from routers import post,user,vote
import auth
from config import settings





models.Base.metadata.create_all(bind=engine)
origins=["*"]
app=FastAPI()
app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
@app.get("/")
def read_root():
    return {"message": "API is working!"}

app.include_router(post.router,prefix="/posts/",tags=["Posts"])
app.include_router(user.router,prefix="/users/",tags=["Users"])
app.include_router(auth.router)
app.include_router(vote.router)

