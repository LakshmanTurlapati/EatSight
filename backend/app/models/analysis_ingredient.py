from sqlalchemy import Column, Integer, Float, ForeignKey
from sqlalchemy.orm import relationship
from ..database import Base


class AnalysisIngredient(Base):
    __tablename__ = "analysis_ingredients"

    id = Column(Integer, primary_key=True, index=True)
    analysis_id = Column(Integer, ForeignKey("analyses.id"), index=True)
    ingredient_id = Column(Integer, ForeignKey("ingredients.id"), index=True)
    grams = Column(Float)

    analysis = relationship("Analysis", back_populates="ingredients")
    ingredient = relationship("Ingredient", back_populates="analysis_ingredients")
