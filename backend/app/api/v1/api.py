from fastapi import APIRouter
from app.api.v1.endpoints import screen

api_router = APIRouter()
api_router.include_router(screen.router, prefix="/screen", tags=["M&A Screening"])
