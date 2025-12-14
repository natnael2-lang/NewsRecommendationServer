import requests
import spacy
from models import Article
from sqlalchemy.orm import Session

nlp = spacy.load("en_core_web_sm")

NEWS_API_URL = "https://newsapi.org/v2/top-headlines?country=us&apiKey=709adb6f4d0f440980aa9ff74f5c38c5"

def fetch_and_store_articles(db: Session):
    response = requests.get(NEWS_API_URL)
    articles = response.json().get("articles", [])
    
    for a in articles[:30]:  # limit to 30 articles
        doc = nlp(a['title'] + " " + (a['description'] or ""))
        keywords = ", ".join([token.lemma_ for token in doc if token.is_alpha and not token.is_stop])
        
        article_obj = Article(
            title=a['title'],
            description=a['description'] or "",
            url=a['url'],
            source=a['source']['name'],
            category=a.get('category', 'general'),
            keywords=keywords
        )
        db.add(article_obj)
    db.commit()


def recommend_articles(interests: list, db: Session):
    # Very simple keyword match
    result = db.query(Article).all()
    recommended = []
    for article in result:
        for interest in interests:
            if interest.lower() in article.keywords.lower():
                recommended.append(article)
                break
    return recommended[:5]
