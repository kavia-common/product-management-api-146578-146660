"""
SQLAlchemy Product model.
"""

from sqlalchemy import Column, Integer, String, Numeric
from ..db.database import Base


class Product(Base):
    """
    Product model mapped to 'products' table.
    """

    __tablename__ = "products"

    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    name = Column(String(255), nullable=False, index=True)
    price = Column(Numeric(10, 2), nullable=False)
    quantity = Column(Integer, nullable=False, default=0)
