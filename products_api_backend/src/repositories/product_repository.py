"""
Repository layer for Product entity, encapsulating database operations.
"""

from typing import List, Optional
from sqlalchemy.orm import Session
from sqlalchemy import select, update, delete
from ..models.product import Product
from ..schemas.product import ProductCreate, ProductUpdate


class ProductRepository:
    """Repository for CRUD operations on products."""

    # PUBLIC_INTERFACE
    def create(self, db: Session, payload: ProductCreate) -> Product:
        """Create and persist a new product."""
        product = Product(name=payload.name, price=payload.price, quantity=payload.quantity)
        db.add(product)
        db.commit()
        db.refresh(product)
        return product

    # PUBLIC_INTERFACE
    def get(self, db: Session, product_id: int) -> Optional[Product]:
        """Retrieve a product by ID."""
        stmt = select(Product).where(Product.id == product_id)
        return db.execute(stmt).scalar_one_or_none()

    # PUBLIC_INTERFACE
    def list(self, db: Session, skip: int = 0, limit: int = 100) -> List[Product]:
        """List products with pagination."""
        stmt = select(Product).offset(skip).limit(limit)
        return list(db.execute(stmt).scalars().all())

    # PUBLIC_INTERFACE
    def update(self, db: Session, product_id: int, payload: ProductUpdate) -> Optional[Product]:
        """Update a product by ID. Returns the updated product or None if not found."""
        current = self.get(db, product_id)
        if current is None:
            return None

        data = payload.dict(exclude_unset=True)
        if not data:
            return current

        stmt = (
            update(Product)
            .where(Product.id == product_id)
            .values(**data)
            .execution_options(synchronize_session="fetch")
        )
        db.execute(stmt)
        db.commit()
        db.refresh(current)
        return current

    # PUBLIC_INTERFACE
    def delete(self, db: Session, product_id: int) -> bool:
        """Delete a product by ID. Returns True if deleted, False if not found."""
        stmt = delete(Product).where(Product.id == product_id)
        result = db.execute(stmt)
        affected = result.rowcount or 0
        if affected > 0:
            db.commit()
            return True
        db.rollback()
        return False
