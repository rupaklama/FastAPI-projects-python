# Session is imported from sqlalchemy.orm to manage database operations in a transactional scope.
from sqlalchemy.orm import Session
from fastapi import HTTPException, status
from schemas import UserRequest
from db.models import DBUser
from db.hash import Hash

def create_user(db: Session, request: UserRequest):
    new_user = DBUser(username=request.username, email=request.email, password=Hash.bcrypt(request.password))
    # Add the new user to the database session, commit the transaction to save it to the database, and refresh the instance to get the updated data from the database.
    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    return new_user

def get_all_users(db: Session):
    return db.query(DBUser).all()

def get_user_by_id(db: Session, user_id: int):
    # first() is used to retrieve the first result of the query
    user = db.query(DBUser).filter(DBUser.id == user_id).first()
    if not user:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="User not found")
    return user

def update_user(db: Session, user_id: int, request: UserRequest):
    user = db.query(DBUser).filter(DBUser.id == user_id).first()
    if not user:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="User not found")
    user.username = request.username
    user.email = request.email
    user.password = Hash.bcrypt(request.password)
    db.commit()
    db.refresh(user)
    return user

def delete_user(db: Session, user_id: int):
    user = db.query(DBUser).filter(DBUser.id == user_id).first()
    if not user:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="User not found")
    db.delete(user)
    db.commit()
    return user
