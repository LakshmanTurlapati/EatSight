from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
import os
from .database import Base, engine
from .api import api_router
from .config import get_settings

settings = get_settings()

# Create tables
Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="EatSight API",
    description="AI-powered nutritional analysis API",
    version="1.0.0",
)

# CORS middleware - allow all origins for local network access
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include API routes
app.include_router(api_router)

# Static files for uploads - use config path
uploads_dir = settings.UPLOAD_DIR
os.makedirs(uploads_dir, exist_ok=True)
app.mount("/uploads", StaticFiles(directory=uploads_dir), name="uploads")

# Frontend static files directory
frontend_dir = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(__file__))), "frontend", "dist")

# Health check endpoint (must be before static files mount)
@app.get("/health")
def health_check():
    return {"status": "ok"}

# Serve frontend static files if dist directory exists (production)
if os.path.isdir(frontend_dir):
    # Mount static assets (js, css, images)
    app.mount("/assets", StaticFiles(directory=os.path.join(frontend_dir, "assets")), name="assets")

    # Catch-all route for SPA - serve index.html for all non-API routes
    @app.get("/{full_path:path}")
    async def serve_spa(request: Request, full_path: str):
        # Don't serve index.html for API routes or uploads
        if full_path.startswith("api/") or full_path.startswith("uploads/"):
            return {"detail": "Not found"}

        index_path = os.path.join(frontend_dir, "index.html")
        if os.path.exists(index_path):
            return FileResponse(index_path)
        return {"detail": "Frontend not found"}
else:
    # Development mode - just show API message
    @app.get("/")
    def read_root():
        return {"message": "EatSight API is running"}
