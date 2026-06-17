from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from schemas import UserRequest, UserResponse
from db import db_user
from db.database import get_db

router = APIRouter(
    prefix="/user",
    tags=["user"]
)

# create a new user
@router.post("/", response_model=UserResponse)
def create_user(request: UserRequest, db: Session = Depends(get_db)):
    return db_user.create_user(db, request)

# get all users
@router.get("/", response_model=list[UserResponse])
def get_all_users(db: Session = Depends(get_db)):
    return db_user.get_all_users(db)

# get a user by id
@router.get("/{user_id}", response_model=UserResponse)
def get_user_by_id(user_id: int, db: Session = Depends(get_db)):
    return db_user.get_user_by_id(db, user_id)

# update a user by id
@router.put("/{user_id}", response_model=UserResponse)
def update_user(user_id: int, request: UserRequest, db: Session = Depends(get_db)):
    return db_user.update_user(db, user_id, request)

# delete a user by id
@router.delete("/{user_id}", response_model=UserResponse)
def delete_user(user_id: int, db: Session = Depends(get_db)):
    return db_user.delete_user(db, user_id)

