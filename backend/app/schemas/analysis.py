from pydantic import BaseModel
from datetime import datetime
from typing import List, Optional


class AnalysisIngredientResponse(BaseModel):
    id: int
    grams: float
    ingredient: dict

    class Config:
        from_attributes = True


class AnalysisResponse(BaseModel):
    id: int
    user_id: int
    image_path: str
    dish_name: Optional[str] = None
    cuisine: Optional[str] = None
    total_calories: float
    total_protein: float
    total_carbs: float
    total_fat: float
    total_fiber: float = 0
    total_sugar: float = 0
    total_saturated_fat: float = 0
    total_sodium: float = 0
    total_cholesterol: float = 0
    cooking_loss: float
    added_oil_tsp: float
    added_sodium_mg: float
    health_summary: Optional[str] = None
    created_at: datetime
    ingredients: List[AnalysisIngredientResponse] = []

    class Config:
        from_attributes = True
