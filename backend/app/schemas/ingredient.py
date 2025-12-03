from pydantic import BaseModel


class IngredientResponse(BaseModel):
    id: int
    name: str
    calories_per_100g: float
    protein_g: float
    carbs_g: float
    fat_g: float
    fiber_g: float
    sugar_g: float
    saturated_fat_g: float
    sodium_mg: float

    class Config:
        from_attributes = True
