# api/api/v1/api.py

from fastapi import APIRouter
from api.v1.endpoints import health, users, generate

api_router = APIRouter()

# Register all the route groups
api_router.include_router(health.router, prefix="/health", tags=["Health"])
api_router.include_router(users.router, prefix="/users", tags=["Users"])
api_router.include_router(generate.router, prefix="/generate", tags=["Content Generation"])
