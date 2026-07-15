from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from schemas import ArticleRequest, ArticleResponse
from db import db_article
from db.database import get_db
from db.models import DBUser
from auth.oauth import get_current_user

router = APIRouter(
    prefix="/articles",
    tags=["articles"]
)

# create a new article
@router.post("/", response_model=ArticleResponse)
def create_article(request: ArticleRequest, db: Session = Depends(get_db)):
    return db_article.create_article(db, request)

# get a single article by id
@router.get("/{article_id}") #, response_model=ArticleResponse)
def get_article(article_id: int, db: Session = Depends(get_db), current_user: DBUser = Depends(get_current_user)):
    return {
        "data": db_article.get_article(db, article_id),
        # "user": current_user
    }

# get all articles
@router.get("/", response_model=list[ArticleResponse])
def get_articles(db: Session = Depends(get_db)):
    return db_article.get_articles(db)

# update an article by id
@router.put("/{article_id}", response_model=ArticleResponse)
def update_article(article_id: int, request: ArticleRequest, db: Session = Depends(get_db)):
    return db_article.update_article(db, article_id, request)

# delete an article by id
@router.delete("/{article_id}")
def delete_article(article_id: int, db: Session = Depends(get_db)):
    db_article.delete_article(db, article_id)
    return {"ok": True}
