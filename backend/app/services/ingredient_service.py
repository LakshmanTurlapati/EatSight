from sqlalchemy.orm import Session
from rapidfuzz import fuzz
from ..models import Ingredient


class IngredientService:
    @staticmethod
    def search_ingredients(db: Session, query: str, threshold: int = 80) -> Ingredient:
        """
        Search for ingredients using fuzzy matching.
        Returns the best match if similarity is above threshold.
        """
        all_ingredients = db.query(Ingredient).all()

        best_match = None
        best_score = 0

        for ingredient in all_ingredients:
            # Use token_set_ratio for better matching with partial names
            score = fuzz.token_set_ratio(query.lower(), ingredient.name.lower())
            if score > best_score and score >= threshold:
                best_score = score
                best_match = ingredient

        return best_match

    @staticmethod
    def get_ingredient_by_name(db: Session, name: str) -> Ingredient:
        """Get exact ingredient by name."""
        return db.query(Ingredient).filter(
            Ingredient.name.ilike(f"%{name}%")
        ).first()

    @staticmethod
    def list_all_ingredients(db: Session) -> list:
        """Get all ingredients."""
        return db.query(Ingredient).all()
