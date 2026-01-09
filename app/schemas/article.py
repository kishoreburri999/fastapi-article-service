from sqlmodel import SQLModel
from typing import Optional
from datetime import datetime


class ArticleBase(SQLModel):
    title: str
    content: str
    summary: Optional[str] = None


class ArticleCreate(ArticleBase):
    pass


class ArticleRead(ArticleBase):
    id: int
    created_at: datetime
    updated_at: datetime


class ArticleUpdate(SQLModel):
    title: Optional[str] = None
    content: Optional[str] = None
    summary: Optional[str] = None
