from pydantic import BaseModel
from typing import List

class RecommendRequest(BaseModel):
    interests: List[str]

class ArticleResponse(BaseModel):
    title: str
    description: str
    url: str
    source: str
    category: str
    keywords: str
