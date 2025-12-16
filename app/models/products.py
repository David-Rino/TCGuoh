from sqlalchemy import Column, Integer, Text, Date, ForeignKey
from sqlalchemy.orm import relationship

from app.core.db import Base

class Category(Base):
    __tablename__ = "categories"
    
    categories_id = Column(Integer, primary_key=True)
    name = Column(Text, nullable=False, unique=True)
    
    sets = relationship("Set", back_populates= "category")
    
class Set(Base):
    __tablename__ = "sets"
    
    set_id = Column(Integer, primary_key=True)
    categories_id = Column(Integer, ForeignKey("categories.categories_id"), nullable=False)
    
    set_name = Column(Text)
    set_code = Column(Text)
    release_date = Column(Date)
    
    category = relationship("Category", back_populates="sets")
