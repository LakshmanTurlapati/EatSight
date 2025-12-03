"""
Script to seed the nutrition database from CSV file.
Run: python -m scripts.seed_nutrition
"""
import csv
import os
from sqlalchemy.orm import Session
import sys

# Add parent directory to path
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from app.database import SessionLocal, engine, Base
from app.models import Ingredient

# Path to the nutrition CSV file
# Check multiple locations: Docker (/app/data), local development (../../data or ../../../data)
def _find_csv_path():
    possible_paths = [
        "/app/data/nutrition.csv",  # Docker container path
        os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(__file__))), "data", "nutrition.csv"),  # eatsight-web/data
        os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(__file__)))), "data", "nutrition.csv"),  # parent/data
    ]
    for path in possible_paths:
        if os.path.exists(path):
            return path
    return possible_paths[0]  # Return Docker path as default

CSV_PATH = _find_csv_path()


def seed_database():
    """Seed the database with nutrition data from CSV."""
    Base.metadata.create_all(bind=engine)
    db = SessionLocal()

    try:
        # Check if data already exists
        existing_count = db.query(Ingredient).count()
        if existing_count > 0:
            print(f"Database already contains {existing_count} ingredients. Skipping seed.")
            return

        print(f"Looking for CSV at: {CSV_PATH}")

        if not os.path.exists(CSV_PATH):
            print(f"CSV file not found at {CSV_PATH}")
            print("Creating sample data instead...")
            create_sample_data(db)
            return

        # Read CSV and insert into database
        with open(CSV_PATH, 'r') as f:
            csv_reader = csv.DictReader(f)
            ingredients = []

            for row in csv_reader:
                ingredient = Ingredient(
                    name=row['name'].lower().strip(),
                    calories_per_100g=float(row['calories_per_100g']),
                    protein_g=float(row['protein_g']),
                    carbs_g=float(row['carbs_g']),
                    fat_g=float(row['fat_g']),
                    fiber_g=float(row.get('fiber_g', 0)),
                    sugar_g=float(row.get('sugar_g', 0)),
                    saturated_fat_g=float(row.get('saturated_fat_g', 0)),
                    sodium_mg=float(row.get('sodium_mg', 0)),
                    cholesterol_mg=float(row.get('cholesterol_mg', 0)),
                )
                ingredients.append(ingredient)

            db.bulk_save_objects(ingredients)
            db.commit()
            print(f"Successfully seeded {len(ingredients)} ingredients")

    except Exception as e:
        db.rollback()
        print(f"Error seeding database: {e}")
        create_sample_data(db)

    finally:
        db.close()


def create_sample_data(db: Session):
    """Create sample nutrition data if CSV is not available."""
    sample_ingredients = [
        Ingredient(name="apple", calories_per_100g=52, protein_g=0.26, carbs_g=13.81, fat_g=0.17,
                  fiber_g=2.4, sugar_g=10.4, saturated_fat_g=0.03, sodium_mg=1, cholesterol_mg=0),
        Ingredient(name="banana", calories_per_100g=89, protein_g=1.09, carbs_g=22.84, fat_g=0.33,
                  fiber_g=2.6, sugar_g=12.2, saturated_fat_g=0.11, sodium_mg=1, cholesterol_mg=0),
        Ingredient(name="chicken breast", calories_per_100g=165, protein_g=31, carbs_g=0, fat_g=3.6,
                  fiber_g=0, sugar_g=0, saturated_fat_g=1.0, sodium_mg=74, cholesterol_mg=85),
        Ingredient(name="rice cooked", calories_per_100g=130, protein_g=2.69, carbs_g=28.17, fat_g=0.28,
                  fiber_g=0.4, sugar_g=0.1, saturated_fat_g=0.08, sodium_mg=1, cholesterol_mg=0),
        Ingredient(name="broccoli", calories_per_100g=34, protein_g=2.82, carbs_g=6.64, fat_g=0.37,
                  fiber_g=2.6, sugar_g=1.7, saturated_fat_g=0.04, sodium_mg=33, cholesterol_mg=0),
        Ingredient(name="olive oil", calories_per_100g=884, protein_g=0, carbs_g=0, fat_g=100,
                  fiber_g=0, sugar_g=0, saturated_fat_g=13.8, sodium_mg=2, cholesterol_mg=0),
        Ingredient(name="salt", calories_per_100g=0, protein_g=0, carbs_g=0, fat_g=0,
                  fiber_g=0, sugar_g=0, saturated_fat_g=0, sodium_mg=38758, cholesterol_mg=0),
    ]

    try:
        db.bulk_save_objects(sample_ingredients)
        db.commit()
        print(f"Successfully created {len(sample_ingredients)} sample ingredients")
    except Exception as e:
        db.rollback()
        print(f"Error creating sample data: {e}")
    finally:
        db.close()


if __name__ == "__main__":
    seed_database()
