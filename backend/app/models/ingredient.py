from sqlalchemy import Column, Integer, String, Float
from sqlalchemy.orm import relationship
from ..database import Base


class Ingredient(Base):
    __tablename__ = "ingredients"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, unique=True, index=True)
    calories_per_100g = Column(Float)
    protein_g = Column(Float)
    carbs_g = Column(Float)
    fat_g = Column(Float)
    fiber_g = Column(Float)
    sugar_g = Column(Float)
    saturated_fat_g = Column(Float)
    sodium_mg = Column(Float)
    cholesterol_mg = Column(Float, default=0)

    analysis_ingredients = relationship("AnalysisIngredient", back_populates="ingredient")
