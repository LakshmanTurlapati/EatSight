"""
Development startup script for EatSight backend.
Handles database migration, seeding, and server startup.

Run: python -m scripts.start_dev
"""
import os
import sys
import sqlite3

# Add parent directory to path
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from app.database import engine, Base
from app.models import Ingredient, Analysis, AnalysisIngredient, User


def get_db_path():
    """Get the SQLite database path from the engine URL."""
    url = str(engine.url)
    if url.startswith("sqlite:///"):
        return url.replace("sqlite:///", "")
    return None


def check_schema_needs_update(db_path):
    """Check if the database schema needs updating."""
    if not os.path.exists(db_path):
        return False  # No database yet, create_all will handle it

    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()

    # Check for new columns in analyses table
    cursor.execute("PRAGMA table_info(analyses)")
    columns = {row[1] for row in cursor.fetchall()}

    new_columns = {'dish_name', 'cuisine', 'health_summary', 'total_fiber',
                   'total_sugar', 'total_saturated_fat', 'total_sodium'}

    missing_columns = new_columns - columns
    conn.close()

    return len(missing_columns) > 0


def add_missing_columns(db_path):
    """Add missing columns to the analyses table."""
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()

    # Get existing columns
    cursor.execute("PRAGMA table_info(analyses)")
    existing_columns = {row[1] for row in cursor.fetchall()}

    # Define new columns with their types and defaults
    new_columns = {
        'dish_name': 'TEXT',
        'cuisine': 'TEXT',
        'health_summary': 'TEXT',
        'total_fiber': 'REAL DEFAULT 0',
        'total_sugar': 'REAL DEFAULT 0',
        'total_saturated_fat': 'REAL DEFAULT 0',
        'total_sodium': 'REAL DEFAULT 0',
    }

    for column, col_type in new_columns.items():
        if column not in existing_columns:
            try:
                cursor.execute(f"ALTER TABLE analyses ADD COLUMN {column} {col_type}")
                print(f"  Added column: {column}")
            except sqlite3.OperationalError as e:
                print(f"  Column {column} already exists or error: {e}")

    conn.commit()
    conn.close()


def check_ingredients_schema(db_path):
    """Check and update ingredients table schema."""
    if not os.path.exists(db_path):
        return

    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()

    cursor.execute("PRAGMA table_info(ingredients)")
    existing_columns = {row[1] for row in cursor.fetchall()}

    new_columns = {
        'fiber_g': 'REAL DEFAULT 0',
        'sugar_g': 'REAL DEFAULT 0',
        'saturated_fat_g': 'REAL DEFAULT 0',
        'sodium_mg': 'REAL DEFAULT 0',
    }

    for column, col_type in new_columns.items():
        if column not in existing_columns:
            try:
                cursor.execute(f"ALTER TABLE ingredients ADD COLUMN {column} {col_type}")
                print(f"  Added column to ingredients: {column}")
            except sqlite3.OperationalError as e:
                print(f"  Column {column} already exists or error: {e}")

    conn.commit()
    conn.close()


def seed_if_needed():
    """Seed the database if ingredients table is empty."""
    from sqlalchemy.orm import Session
    from app.database import SessionLocal

    db = SessionLocal()
    count = db.query(Ingredient).count()
    db.close()

    if count == 0:
        print("\n[3/4] Seeding nutrition database...")
        from scripts.seed_nutrition import seed_database
        seed_database()
    else:
        print(f"\n[3/4] Database already has {count} ingredients. Skipping seed.")


def main():
    print("=" * 50)
    print("EatSight Development Startup")
    print("=" * 50)

    db_path = get_db_path()

    # Step 1: Check/create database schema
    print("\n[1/4] Checking database schema...")
    if db_path and os.path.exists(db_path):
        if check_schema_needs_update(db_path):
            print("  Schema update needed. Adding new columns...")
            add_missing_columns(db_path)
            check_ingredients_schema(db_path)
            print("  Schema updated successfully.")
        else:
            print("  Schema is up to date.")
    else:
        print("  Creating new database...")
        Base.metadata.create_all(bind=engine)
        print("  Database created.")

    # Step 2: Ensure all tables exist
    print("\n[2/4] Ensuring all tables exist...")
    Base.metadata.create_all(bind=engine)
    print("  All tables verified.")

    # Step 3: Seed if needed
    seed_if_needed()

    # Step 4: Start server
    print("\n[4/4] Starting development server...")
    print("-" * 50)
    print("Server will be available at: http://localhost:8000")
    print("API docs at: http://localhost:8000/docs")
    print("-" * 50)

    import uvicorn
    uvicorn.run("app.main:app", host="0.0.0.0", port=8000, reload=True)


if __name__ == "__main__":
    main()
