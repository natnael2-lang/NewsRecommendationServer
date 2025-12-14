from fastapi import FastAPI, Depends
from sqlalchemy.orm import Session
from database import SessionLocal, engine, Base
from service import fetch_and_store_articles, recommend_articles
from schemas import RecommendRequest, ArticleResponse
from fastapi.middleware.cors import CORSMiddleware

from models import Article

# Create tables
Base.metadata.create_all(bind=engine)

app = FastAPI()

# Allow frontend requests
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@app.post("/api/recommend", response_model=list[ArticleResponse])
def recommend(req: RecommendRequest, db: Session = Depends(get_db)):
    return recommend_articles(req.interests, db)

@app.get("/api/fetch_articles")
def fetch_articles(db: Session = Depends(get_db)):
    fetch_and_store_articles(db)
    return {"status": "fetched and stored"}
