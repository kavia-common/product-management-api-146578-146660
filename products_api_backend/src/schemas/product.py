"""
Pydantic schemas for Product resources.
"""

from pydantic import BaseModel, Field, condecimal, conint
from typing import Optional


class ProductBase(BaseModel):
    """Base fields shared by create and update operations."""

    name: str = Field(..., description="Product name", min_length=1, max_length=255)
    price: condecimal(max_digits=12, decimal_places=2) = Field(..., description="Product price")
    quantity: conint(ge=0) = Field(..., description="Units available in stock")


class ProductCreate(ProductBase):
    """Payload for creating a product."""
    pass


class ProductUpdate(BaseModel):
    """Payload for updating a product; all fields optional."""
    name: Optional[str] = Field(None, description="Product name", min_length=1, max_length=255)
    price: Optional[condecimal(max_digits=12, decimal_places=2)] = Field(None, description="Product price")
    quantity: Optional[conint(ge=0)] = Field(None, description="Units available in stock")


class ProductOut(ProductBase):
    """Response schema for product resources."""

    id: int = Field(..., description="Product unique identifier")

    class Config:
        from_attributes = True
