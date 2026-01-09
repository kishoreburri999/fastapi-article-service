from fastapi import APIRouter, Depends
from sqlmodel import Session, select

from app.db.models import Article
from app.db.session import get_db
from app.schemas.article import (
    ArticleCreate,
    ArticleRead,
)

router = APIRouter(
    prefix="/articles",
    tags=["Articles"]
)


@router.post("/", response_model=ArticleRead)
def create_article(
    article_in: ArticleCreate,
    db: Session = Depends(get_db),
):
    article = Article.from_orm(article_in)
    db.add(article)
    db.commit()
    db.refresh(article)
    return article


@router.get("/", response_model=list[ArticleRead])
def get_articles(
    db: Session = Depends(get_db),
):
    return db.exec(select(Article)).all()
