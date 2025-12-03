from sqlalchemy import Column, Integer, String, Float, DateTime, ForeignKey, Text
from sqlalchemy.orm import relationship
from datetime import datetime
from ..database import Base


class Analysis(Base):
    __tablename__ = "analyses"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), index=True)
    image_path = Column(String)
    dish_name = Column(String, nullable=True)
    cuisine = Column(String, nullable=True)
    total_calories = Column(Float)
    total_protein = Column(Float)
    total_carbs = Column(Float)
    total_fat = Column(Float)
    total_fiber = Column(Float, default=0)
    total_sugar = Column(Float, default=0)
    total_saturated_fat = Column(Float, default=0)
    total_sodium = Column(Float, default=0)
    total_cholesterol = Column(Float, default=0)
    cooking_loss = Column(Float, default=0)
    added_oil_tsp = Column(Float, default=0)
    added_sodium_mg = Column(Float, default=0)
    health_summary = Column(Text, nullable=True)
    created_at = Column(DateTime, default=datetime.utcnow, index=True)

    owner = relationship("User", back_populates="analyses")
    ingredients = relationship("AnalysisIngredient", back_populates="analysis", cascade="all, delete-orphan")
