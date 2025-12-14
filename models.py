from sqlalchemy import Column, Integer, String
from database import Base

class Article(Base):
    __tablename__ = "articles"
    id = Column(Integer, primary_key=True, index=True)
    title = Column(String)
    description = Column(String)
    url = Column(String)
    source = Column(String)
    category = Column(String)
    keywords = Column(String)
