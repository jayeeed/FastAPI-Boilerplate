from fastapi import APIRouter, Depends, HTTPException, status
from typing import Any, List
from sqlalchemy.orm import Session

from app.apis.deps import get_db, get_current_active_user
from app.models.user import User as UserModel
from app.schemas.product import Product, ProductCreate, ProductUpdate
from app.services.product import product as product_service

router = APIRouter()


@router.get("/", response_model=List[Product])
def read_products(
    db: Session = Depends(get_db),
    skip: int = 0,
    limit: int = 100,
) -> Any:
    """Retrieve products with pagination."""
    return product_service.get_multi(db, skip=skip, limit=limit)


@router.get("/{product_id}", response_model=Product)
def read_product(
    product_id: int,
    db: Session = Depends(get_db),
) -> Any:
    """Get a single product by ID."""
    product = product_service.get(db, id=product_id)
    if not product:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Product not found",
        )
    return product


@router.post(
    "/", response_model=Product, status_code=status.HTTP_201_CREATED
)
def create_product(
    *,
    db: Session = Depends(get_db),
    product_in: ProductCreate,
    current_user: UserModel = Depends(get_current_active_user),
) -> Any:
    """Create a new product. Requires authentication."""
    return product_service.create(db, obj_in=product_in)


@router.put("/{product_id}", response_model=Product)
def update_product(
    *,
    product_id: int,
    db: Session = Depends(get_db),
    product_in: ProductUpdate,
    current_user: UserModel = Depends(get_current_active_user),
) -> Any:
    """Update an existing product. Requires authentication."""
    product = product_service.get(db, id=product_id)
    if not product:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Product not found",
        )
    return product_service.update(db, db_obj=product, obj_in=product_in)


@router.delete("/{product_id}", response_model=Product)
def delete_product(
    *,
    product_id: int,
    db: Session = Depends(get_db),
    current_user: UserModel = Depends(get_current_active_user),
) -> Any:
    """Delete a product. Requires authentication."""
    product = product_service.remove(db, id=product_id)
    if not product:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Product not found",
        )
    return product
