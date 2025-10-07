from fastapi import APIRouter, Depends, FastAPI, HTTPException,Response,status,Depends
from http import HTTPStatus
from typing import List, Optional
from fastapi.routing import APIRoute
from database import engine,SessionLocal,get_db
from sqlalchemy.orm import Session
import models,utils,schemas
import time

router=APIRouter()


@router.post("/")
def create_user( user:schemas.UserCreate,db:Session=Depends(get_db),status_code=status.HTTP_201_CREATED ):

    #hash the password-user.password
    hash_password=utils.hash(user.password)
    user.password=hash_password

    user_new=models.User(**user.dict())
    db.add(user_new)
    db.commit()
    db.refresh(user_new)
    return user_new

@router.get("/", response_model=List[schemas.UserOut])
def get_all_user(db: Session = Depends(get_db)):
    users = db.query(models.User).all()
    return users

@router.get("/{id}", response_model=schemas.UserOut)
def get_user(id:int,db:Session=Depends(get_db)):
    
 getUser=  db.query(models.User).filter(models.User.id==id).first()
 
 if not getUser:
     raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=f"{id} kullanıcı bulunamadı")
    
 return getUser