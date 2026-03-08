from typing import Optional

from sqlalchemy.orm import Session

from app.models.product import Product
from app.schemas.product import ProductCreate, ProductUpdate
from app.services.base import CRUDBase


class CRUDProduct(CRUDBase[Product, ProductCreate, ProductUpdate]):
    """Product-specific CRUD operations."""

    def get_by_name(
        self, db: Session, *, name: str
    ) -> Optional[Product]:
        """Get a product by its name."""
        return (
            db.query(self.model)
            .filter(self.model.name == name)
            .first()
        )


product = CRUDProduct(Product)
