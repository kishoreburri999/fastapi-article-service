from fastapi import FastAPI
from app.routes.articles import router as article_router

app = FastAPI(title="FastAPI Article Service")

app.include_router(article_router)

@app.get("/")
def root():
    return {"message": "API running"}
