from sqlalchemy.orm import Session
from typing import Optional
from ..models import Ingredient, Analysis, AnalysisIngredient
from .ingredient_service import IngredientService


# FDA Daily Values for percentage calculations (based on 2000 calorie diet)
DAILY_VALUES = {
    "calories": 2000,
    "fat": 78,  # grams
    "saturated_fat": 20,  # grams
    "carbs": 275,  # grams
    "fiber": 28,  # grams
    "protein": 50,  # grams
    "sodium": 2300,  # mg
    "cholesterol": 300,  # mg
}


class NutritionService:
    @staticmethod
    def calculate_nutrition(
        db: Session,
        ingredients_data: list,
        cooking_loss: float = 0,
        added_oil_tsp: float = 0,
        added_sodium_mg: float = 0,
    ) -> dict:
        """
        Calculate complete nutrition information for a meal.

        ingredients_data: list of {"name": str, "grams": float}
        cooking_loss: 0-1 (fraction of weight lost)
        added_oil_tsp: teaspoons of oil
        added_sodium_mg: mg of salt
        """
        total_calories = 0
        total_protein = 0
        total_carbs = 0
        total_fat = 0
        total_fiber = 0
        total_sugar = 0
        total_saturated_fat = 0
        total_sodium = 0
        total_cholesterol = 0

        analysis_ingredients = []

        for ing_data in ingredients_data:
            ingredient_name = ing_data.get("name", "")
            grams = ing_data.get("grams", 0)

            if not ingredient_name or grams <= 0:
                continue

            # Find matching ingredient in database
            ingredient = IngredientService.search_ingredients(db, ingredient_name)

            if ingredient:
                # Calculate nutrition per portion
                portion_ratio = grams / 100

                calories = ingredient.calories_per_100g * portion_ratio
                protein = ingredient.protein_g * portion_ratio
                carbs = ingredient.carbs_g * portion_ratio
                fat = ingredient.fat_g * portion_ratio
                fiber = (ingredient.fiber_g or 0) * portion_ratio
                sugar = (ingredient.sugar_g or 0) * portion_ratio
                saturated_fat = (ingredient.saturated_fat_g or 0) * portion_ratio
                sodium = (ingredient.sodium_mg or 0) * portion_ratio
                cholesterol = (ingredient.cholesterol_mg or 0) * portion_ratio

                # Apply cooking loss (reduce by loss factor)
                if cooking_loss > 0:
                    loss_factor = 1 - cooking_loss
                    calories *= loss_factor
                    protein *= loss_factor
                    carbs *= loss_factor
                    fat *= loss_factor
                    fiber *= loss_factor
                    sugar *= loss_factor
                    saturated_fat *= loss_factor
                    sodium *= loss_factor
                    cholesterol *= loss_factor

                total_calories += calories
                total_protein += protein
                total_carbs += carbs
                total_fat += fat
                total_fiber += fiber
                total_sugar += sugar
                total_saturated_fat += saturated_fat
                total_sodium += sodium
                total_cholesterol += cholesterol

                analysis_ingredients.append({
                    "ingredient_id": ingredient.id,
                    "grams": grams,
                    "ingredient": ingredient
                })

        # Add oil (1 tsp = 4.5g of olive oil)
        # Olive oil: 884 cal/100g, 100g fat, 13.8g saturated fat
        if added_oil_tsp > 0:
            oil_grams = added_oil_tsp * 4.5
            oil_ratio = oil_grams / 100
            total_calories += 884 * oil_ratio
            total_fat += 100 * oil_ratio
            total_saturated_fat += 13.8 * oil_ratio

        # Add sodium from salt
        if added_sodium_mg > 0:
            total_sodium += added_sodium_mg

        return {
            "total_calories": round(total_calories, 2),
            "total_protein": round(total_protein, 2),
            "total_carbs": round(total_carbs, 2),
            "total_fat": round(total_fat, 2),
            "total_fiber": round(total_fiber, 2),
            "total_sugar": round(total_sugar, 2),
            "total_saturated_fat": round(total_saturated_fat, 2),
            "total_sodium": round(total_sodium, 2),
            "total_cholesterol": round(total_cholesterol, 2),
            "ingredients": analysis_ingredients,
            "cooking_loss": cooking_loss,
            "added_oil_tsp": added_oil_tsp,
            "added_sodium_mg": added_sodium_mg,
        }

    @staticmethod
    def calculate_daily_value_percentages(nutrition_data: dict) -> dict:
        """Calculate Daily Value percentages for nutrition facts label."""
        return {
            "calories_dv": round((nutrition_data["total_calories"] / DAILY_VALUES["calories"]) * 100, 1),
            "fat_dv": round((nutrition_data["total_fat"] / DAILY_VALUES["fat"]) * 100, 1),
            "saturated_fat_dv": round((nutrition_data["total_saturated_fat"] / DAILY_VALUES["saturated_fat"]) * 100, 1),
            "carbs_dv": round((nutrition_data["total_carbs"] / DAILY_VALUES["carbs"]) * 100, 1),
            "fiber_dv": round((nutrition_data["total_fiber"] / DAILY_VALUES["fiber"]) * 100, 1),
            "protein_dv": round((nutrition_data["total_protein"] / DAILY_VALUES["protein"]) * 100, 1),
            "sodium_dv": round((nutrition_data["total_sodium"] / DAILY_VALUES["sodium"]) * 100, 1),
            "cholesterol_dv": round((nutrition_data.get("total_cholesterol", 0) / DAILY_VALUES["cholesterol"]) * 100, 1),
        }

    @staticmethod
    def save_analysis(
        db: Session,
        user_id: int,
        image_path: str,
        nutrition_data: dict,
        dish_name: Optional[str] = None,
        cuisine: Optional[str] = None,
        health_summary: Optional[str] = None,
    ) -> Analysis:
        """Save analysis to database."""
        analysis = Analysis(
            user_id=user_id,
            image_path=image_path,
            dish_name=dish_name,
            cuisine=cuisine,
            total_calories=nutrition_data["total_calories"],
            total_protein=nutrition_data["total_protein"],
            total_carbs=nutrition_data["total_carbs"],
            total_fat=nutrition_data["total_fat"],
            total_fiber=nutrition_data.get("total_fiber", 0),
            total_sugar=nutrition_data.get("total_sugar", 0),
            total_saturated_fat=nutrition_data.get("total_saturated_fat", 0),
            total_sodium=nutrition_data.get("total_sodium", 0),
            total_cholesterol=nutrition_data.get("total_cholesterol", 0),
            cooking_loss=nutrition_data.get("cooking_loss", 0),
            added_oil_tsp=nutrition_data.get("added_oil_tsp", 0),
            added_sodium_mg=nutrition_data.get("added_sodium_mg", 0),
            health_summary=health_summary,
        )

        db.add(analysis)
        db.flush()  # Flush to get the analysis ID

        # Save ingredients
        for ing_data in nutrition_data.get("ingredients", []):
            analysis_ingredient = AnalysisIngredient(
                analysis_id=analysis.id,
                ingredient_id=ing_data["ingredient_id"],
                grams=ing_data["grams"],
            )
            db.add(analysis_ingredient)

        db.commit()
        db.refresh(analysis)
        return analysis
