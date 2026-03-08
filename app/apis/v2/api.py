from fastapi import APIRouter
from app.apis.v2.endpoints import products

api_router = APIRouter()
api_router.include_router(products.router, prefix="/products", tags=["products"])
