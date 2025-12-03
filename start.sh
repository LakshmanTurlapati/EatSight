#!/bin/bash
set -e

# Create uploads directory in persistent volume if it doesn't exist
mkdir -p /data/uploads

# Check if database exists, if not seed it
if [ ! -f /data/eatsight.db ]; then
    echo "Database not found. Seeding nutrition data..."
    cd /app/backend
    python -m scripts.seed_nutrition
    echo "Database seeded successfully."
fi

# Start the FastAPI server
echo "Starting EatSight API server..."
cd /app/backend
exec uvicorn app.main:app --host 0.0.0.0 --port 8000
