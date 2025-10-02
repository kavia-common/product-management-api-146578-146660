"""
Products API routes.

This module defines REST endpoints for full CRUD operations on products.
"""

from typing import List
from fastapi import APIRouter, Depends, HTTPException, Path, Query, status
from sqlalchemy.orm import Session
from ..db.database import get_db
from ..repositories.product_repository import ProductRepository
from ..schemas.product import ProductCreate, ProductUpdate, ProductOut

router = APIRouter(prefix="/products", tags=["Products"])
repo = ProductRepository()


@router.post(
    "",
    response_model=ProductOut,
    status_code=status.HTTP_201_CREATED,
    summary="Create a new product",
    description="Create a product resource with name, price, and quantity.",
    responses={
        201: {"description": "Product created successfully."},
        422: {"description": "Validation error."},
    },
)
# PUBLIC_INTERFACE
def create_product(payload: ProductCreate, db: Session = Depends(get_db)) -> ProductOut:
    """Create a Product and return the newly created resource."""
    product = repo.create(db, payload)
    return ProductOut.model_validate(product)


@router.get(
    "",
    response_model=List[ProductOut],
    summary="List products",
    description="Retrieve a list of products with optional pagination.",
)
# PUBLIC_INTERFACE
def list_products(
    skip: int = Query(0, ge=0, description="Number of items to skip"),
    limit: int = Query(100, ge=1, le=1000, description="Maximum items to return"),
    db: Session = Depends(get_db),
) -> List[ProductOut]:
    """Return a paginated list of products."""
    items = repo.list(db, skip=skip, limit=limit)
    return [ProductOut.model_validate(p) for p in items]


@router.get(
    "/{product_id}",
    response_model=ProductOut,
    summary="Get product by ID",
    description="Retrieve a single product by its unique identifier.",
    responses={404: {"description": "Product not found."}},
)
# PUBLIC_INTERFACE
def get_product(
    product_id: int = Path(..., ge=1, description="Product ID"),
    db: Session = Depends(get_db),
) -> ProductOut:
    """Return a product by ID or raise 404 if not found."""
    product = repo.get(db, product_id)
    if product is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Product not found")
    return ProductOut.model_validate(product)


@router.put(
    "/{product_id}",
    response_model=ProductOut,
    summary="Replace product",
    description="Replace a product resource entirely with the provided payload.",
    responses={404: {"description": "Product not found."}},
)
# PUBLIC_INTERFACE
def replace_product(
    payload: ProductCreate,
    product_id: int = Path(..., ge=1, description="Product ID"),
    db: Session = Depends(get_db),
) -> ProductOut:
    """Replace an existing product by ID or raise 404 if not found."""
    existing = repo.get(db, product_id)
    if existing is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Product not found")
    updated = repo.update(db, product_id, ProductUpdate(**payload.dict()))
    # repo.update returns Optional[Product], safe because we already checked existence
    return ProductOut.model_validate(updated)  # type: ignore[arg-type]


@router.patch(
    "/{product_id}",
    response_model=ProductOut,
    summary="Update product partially",
    description="Partially update a product resource.",
    responses={404: {"description": "Product not found."}},
)
# PUBLIC_INTERFACE
def update_product(
    payload: ProductUpdate,
    product_id: int = Path(..., ge=1, description="Product ID"),
    db: Session = Depends(get_db),
) -> ProductOut:
    """Partially update a product by ID or raise 404 if not found."""
    updated = repo.update(db, product_id, payload)
    if updated is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Product not found")
    return ProductOut.model_validate(updated)


@router.delete(
    "/{product_id}",
    status_code=status.HTTP_204_NO_CONTENT,
    summary="Delete product",
    description="Delete a product by ID.",
    responses={404: {"description": "Product not found."}, 204: {"description": "Deleted."}},
)
# PUBLIC_INTERFACE
def delete_product(
    product_id: int = Path(..., ge=1, description="Product ID"),
    db: Session = Depends(get_db),
) -> None:
    """Delete a product by ID. Returns 204 on success or 404 if not found."""
    ok = repo.delete(db, product_id)
    if not ok:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Product not found")
    return None
