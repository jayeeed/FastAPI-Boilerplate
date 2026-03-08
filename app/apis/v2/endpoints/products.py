from fastapi import APIRouter, Depends, HTTPException, status
from typing import Any, List
from sqlalchemy.orm import Session

from app.apis.deps import get_db
from app.schemas.product import Product
from app.services.product import product as product_service

router = APIRouter()


@router.get("/", response_model=List[Product])
def read_products(
    db: Session = Depends(get_db),
    skip: int = 0,
    limit: int = 100,
) -> Any:
    """
    Retrieve products (v2 - with extended metadata).
    Add v2-specific logic here as needed.
    """
    return product_service.get_multi(db, skip=skip, limit=limit)


@router.get("/{product_id}", response_model=Product)
def read_product(
    product_id: int,
    db: Session = Depends(get_db),
) -> Any:
    """Get a single product by ID (v2)."""
    product = product_service.get(db, id=product_id)
    if not product:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Product not found",
        )
    return product
