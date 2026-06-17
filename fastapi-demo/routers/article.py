from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from schemas import ArticleRequest, ArticleResponse
from db import db_article
from db.database import get_db

router = APIRouter(
    prefix="/articles",
    tags=["articles"]
)

# create a new article
@router.post("/", response_model=ArticleResponse)
def create_article(request: ArticleRequest, db: Session = Depends(get_db)):
    return db_article.create_article(db, request)

# get a single article by id
@router.get("/{article_id}", response_model=ArticleResponse)
def get_article(article_id: int, db: Session = Depends(get_db)):
    return db_article.get_article(db, article_id)

# get all articles
@router.get("/", response_model=list[ArticleResponse])
def get_articles(db: Session = Depends(get_db)):
    return db_article.get_articles(db)
