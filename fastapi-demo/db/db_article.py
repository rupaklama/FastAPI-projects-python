from fastapi import HTTPException, status
from sqlalchemy.orm import Session
from schemas import ArticleRequest
from db.models import DBArticle 
from exceptions import CustomException

def create_article(db: Session, request: ArticleRequest):
    if "bad words" in request.content:
        raise CustomException("Inappropriate content is not allowed")
      
    new_article = DBArticle(title=request.title, content=request.content, is_published=request.is_published, author_id=request.author_id)
    db.add(new_article)
    db.commit()
    db.refresh(new_article)
    return new_article

def get_article(db: Session, article_id: int):
    article = db.query(DBArticle).filter(DBArticle.id == article_id).first()
    if not article:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Article not found")
    return article

def get_articles(db: Session):
    return db.query(DBArticle).all()

def update_article(db: Session, article_id: int, request: ArticleRequest):
    article = db.query(DBArticle).filter(DBArticle.id == article_id).first()
    article.title = request.title
    article.content = request.content
    article.is_published = request.is_published
    article.author_id = request.author_id
    db.commit()
    db.refresh(article)
    return article

def delete_article(db: Session, article_id: int):
    article = db.query(DBArticle).filter(DBArticle.id == article_id).first()
    db.delete(article)
    db.commit()
    return article
