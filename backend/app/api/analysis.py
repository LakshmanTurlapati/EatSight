from typing import Optional
from fastapi import APIRouter, Depends, HTTPException, UploadFile, File, status
from sqlalchemy.orm import Session
import os
import uuid
from ..database import get_db
from ..models import User
from ..utils.dependencies import get_current_user
from ..services.ai_service import AIService
from ..services.nutrition_service import NutritionService
from ..schemas.analysis import AnalysisResponse
from ..config import get_settings

router = APIRouter()

# Get upload directory from config (supports both local and production)
settings = get_settings()
UPLOAD_DIR = settings.UPLOAD_DIR
os.makedirs(UPLOAD_DIR, exist_ok=True)


@router.post("/analyze")
def analyze_image(
    file: UploadFile = File(...),
    db: Session = Depends(get_db),
):
    """Analyze food image and return nutrition breakdown. No auth required."""
    if not file.content_type.startswith("image/"):
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="File must be an image",
        )

    # Save uploaded image
    file_extension = os.path.splitext(file.filename)[1]
    unique_filename = f"{uuid.uuid4()}{file_extension}"
    file_path = os.path.join(UPLOAD_DIR, unique_filename)

    with open(file_path, "wb") as f:
        content = file.file.read()
        f.write(content)

    try:
        # Analyze image using AI
        ai_response = AIService.analyze_food_image(file_path)

        # Extract dish info from AI response
        dish_name = ai_response.get("dishName", "Unknown Dish")
        cuisine = ai_response.get("cuisine", "Unknown")

        # Calculate nutrition
        nutrition_data = NutritionService.calculate_nutrition(
            db,
            ingredients_data=ai_response.get("ingredients", []),
            cooking_loss=ai_response.get("cookingLoss", 0),
            added_oil_tsp=ai_response.get("addedOilTsp", 0),
            added_sodium_mg=ai_response.get("addedSodiumMg", 0),
        )

        # Generate health summary using AI
        health_summary = AIService.generate_health_summary(
            dish_name=dish_name,
            cuisine=cuisine,
            calories=nutrition_data["total_calories"],
            protein=nutrition_data["total_protein"],
            carbs=nutrition_data["total_carbs"],
            fat=nutrition_data["total_fat"],
            fiber=nutrition_data["total_fiber"],
            sugar=nutrition_data["total_sugar"],
            saturated_fat=nutrition_data["total_saturated_fat"],
            sodium=nutrition_data["total_sodium"],
        )

        # Return results without saving to database (no user)
        return {
            "id": 0,
            "user_id": None,
            "image_path": unique_filename,
            "dish_name": dish_name,
            "cuisine": cuisine,
            "total_calories": nutrition_data["total_calories"],
            "total_protein": nutrition_data["total_protein"],
            "total_carbs": nutrition_data["total_carbs"],
            "total_fat": nutrition_data["total_fat"],
            "total_fiber": nutrition_data["total_fiber"],
            "total_sugar": nutrition_data["total_sugar"],
            "total_saturated_fat": nutrition_data["total_saturated_fat"],
            "total_sodium": nutrition_data["total_sodium"],
            "total_cholesterol": nutrition_data["total_cholesterol"],
            "cooking_loss": nutrition_data["cooking_loss"],
            "added_oil_tsp": nutrition_data["added_oil_tsp"],
            "added_sodium_mg": nutrition_data["added_sodium_mg"],
            "health_summary": health_summary,
            "created_at": None,
            "ingredients": [
                {
                    "id": 0,
                    "grams": ing["grams"],
                    "ingredient": {
                        "id": ing["ingredient"].id,
                        "name": ing["ingredient"].name,
                        "calories_per_100g": ing["ingredient"].calories_per_100g,
                        "protein_g": ing["ingredient"].protein_g,
                        "carbs_g": ing["ingredient"].carbs_g,
                        "fat_g": ing["ingredient"].fat_g,
                        "fiber_g": ing["ingredient"].fiber_g,
                        "sugar_g": ing["ingredient"].sugar_g,
                        "saturated_fat_g": ing["ingredient"].saturated_fat_g,
                        "sodium_mg": ing["ingredient"].sodium_mg,
                        "cholesterol_mg": ing["ingredient"].cholesterol_mg,
                    }
                }
                for ing in nutrition_data.get("ingredients", [])
            ]
        }
    except Exception as e:
        # Clean up uploaded file if analysis fails
        if os.path.exists(file_path):
            os.remove(file_path)
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Error analyzing image: {str(e)}",
        )


@router.get("/history")
def get_analysis_history(
    skip: int = 0,
    limit: int = 50,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    """Get user's analysis history."""
    analyses = db.query(db.query(__import__('app.models', fromlist=['Analysis']).Analysis)).filter(
        __import__('app.models', fromlist=['Analysis']).Analysis.user_id == current_user.id
    ).order_by(
        __import__('app.models', fromlist=['Analysis']).Analysis.created_at.desc()
    ).offset(skip).limit(limit).all()

    return analyses


@router.get("/{analysis_id}", response_model=AnalysisResponse)
def get_analysis(
    analysis_id: int,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    """Get specific analysis."""
    from ..models import Analysis

    analysis = db.query(Analysis).filter(
        Analysis.id == analysis_id,
        Analysis.user_id == current_user.id,
    ).first()

    if not analysis:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Analysis not found",
        )

    return analysis
