from fastapi import APIRouter
from .auth import router as auth_router
from .users import router as users_router
from .videos import router as videos_router
from .templates import router as templates_router

api_router = APIRouter()

api_router.include_router(auth_router, prefix="/auth", tags=["Authentication"])
api_router.include_router(users_router, prefix="/users", tags=["Users"])
api_router.include_router(videos_router, prefix="/videos", tags=["Videos"])
api_router.include_router(templates_router, prefix="/templates", tags=["Templates"])
