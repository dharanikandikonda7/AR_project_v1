from fastapi import APIRouter
from app.api.v1 import auth, users, projects, uploads, ar, collections, analytics

api_router = APIRouter()
api_router.include_router(auth.router, prefix="/auth", tags=["auth"])
api_router.include_router(users.router, prefix="/users", tags=["users"])
api_router.include_router(projects.router, prefix="/projects", tags=["projects"])
api_router.include_router(uploads.router, prefix="/uploads", tags=["uploads"])
api_router.include_router(ar.router, prefix="/ar", tags=["ar"])
api_router.include_router(collections.router, prefix="/collections", tags=["collections"])
api_router.include_router(analytics.router, prefix="/analytics", tags=["analytics"])
