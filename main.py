from enum import auto
from multiprocessing import synchronize

from tkinter.messagebox import RETRY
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

app=FastAPI()

app.include_router(post.router,prefix="/posts",tags=["Posts"])
app.include_router(user.router,prefix="/users",tags=["Users"])
app.include_router(auth.router)
app.include_router(vote.router)

