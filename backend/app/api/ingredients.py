from fastapi import APIRouter, Depends, Query
from sqlalchemy.orm import Session
from ..database import get_db
from ..schemas.ingredient import IngredientResponse
from ..services.ingredient_service import IngredientService

router = APIRouter()


@router.get("/search", response_model=list)
def search_ingredients(
    q: str = Query(..., min_length=1),
    db: Session = Depends(get_db),
):
    """Search ingredients by name."""
    ingredient = IngredientService.search_ingredients(db, q)
    if ingredient:
        return [{
            "id": ingredient.id,
            "name": ingredient.name,
            "calories_per_100g": ingredient.calories_per_100g,
            "protein_g": ingredient.protein_g,
            "carbs_g": ingredient.carbs_g,
            "fat_g": ingredient.fat_g,
        }]
    return []


@router.get("", response_model=list)
def list_ingredients(
    skip: int = 0,
    limit: int = 100,
    db: Session = Depends(get_db),
):
    """List all ingredients."""
    ingredients = IngredientService.list_all_ingredients(db)
    return ingredients[skip:skip + limit]
