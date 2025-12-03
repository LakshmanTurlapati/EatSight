from fastapi import APIRouter
from . import auth, analysis, ingredients, users

api_router = APIRouter(prefix="/api", tags=["api"])
api_router.include_router(auth.router, prefix="/auth", tags=["auth"])
api_router.include_router(analysis.router, prefix="/analysis", tags=["analysis"])
api_router.include_router(ingredients.router, prefix="/ingredients", tags=["ingredients"])
api_router.include_router(users.router, prefix="/users", tags=["users"])
