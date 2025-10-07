
from fastapi import APIRouter, FastAPI , HTTPException,Response,status,Depends
from http import HTTPStatus
from database import engine,SessionLocal,get_db
from sqlalchemy.orm import Session
import oauth2
import utils,schemas,models
from typing import List,Optional
import time

router=APIRouter()
@router.get("/")
def test_posts(db:Session=Depends(get_db), current_user:int=Depends(oauth2.get_current_user)):


    db_query=db.query(models.Post).filter(models.Post.owner_id==current_user.id).all()
    return db_query

@router.post("/",
          status_code=status.HTTP_201_CREATED,response_model=schemas.Post)
def create_post(post:schemas.PostCreate, db:Session=Depends(get_db),current_user: int=Depends(oauth2.get_current_user)):
   print(current_user.email)
   new_post= models.Post(owner_id=current_user.id,**post.dict() )
   db.add(new_post)
   db.commit()
   db.refresh(new_post)
   return new_post

@router.get("/{id}")
def get_post(id:int, db:Session=Depends(get_db),current_user: int=Depends(oauth2.get_current_user)):
    post_id=db.query(models.Post).filter(models.Post.id==id).first()

    if not post_id:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,
                    detail=f"post {id} not found")

    return post_id

@router.delete("/{id}")
def delete_post(id:int,db:Session=Depends(get_db),current_user: int=Depends(oauth2.get_current_user)):

    post_query=db.query(models.Post).filter(models.Post.id==id)
    post=post_query.first()
    if not post:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,
             detail=f"post {id} not found")
    if post.owner_id != current_user.id:
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="Not authorized to perform requested action")

    post_query.delete(synchronize_session=False)
    db.commit()

@router.put("/{id}")
def update_post(id:int,post:schemas.PostCreate,db:Session=Depends(get_db),current_user: int=Depends(oauth2.get_current_user)):
  post_query=  db.query(models.Post).filter(models.Post.id==id)
  post=post_query.first()
  if not post:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,
             detail=f"post {id} not found")
  if post.owner_id != current_user.id:
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="Not authorized to perform requested action")      
  
  post_query.update(post.dict(),synchronize_session=False)
  db.commit()
  return 
