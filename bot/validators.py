# bot/validators.py
from pydantic import BaseModel, field_validator, confloat
from typing import Optional

class OrderModel(BaseModel):
    symbol: str
    side: str
    order_type: str
    quantity: float
    price: Optional[float] = None

    @field_validator('side')
    @classmethod
    def validate_side(cls, v: str) -> str:
        v = v.upper()
        if v not in ['BUY', 'SELL']:
            raise ValueError("Side must be strictly 'BUY' or 'SELL'.")
        return v

    @field_validator('order_type')
    @classmethod
    def validate_order_type(cls, v: str) -> str:
        v = v.upper()
        if v not in ['MARKET', 'LIMIT']:
            raise ValueError("Order type must be 'MARKET' or 'LIMIT'.")
        return v

    @field_validator('quantity')
    @classmethod
    def validate_quantity(cls, v: float) -> float:
        if v <= 0:
            raise ValueError("Quantity must be greater than 0")
        return v

    @field_validator('price')
    @classmethod
    def validate_price(cls, v: Optional[float], info) -> Optional[float]:
        # If the order is a LIMIT order, price is mandatory and must be > 0
        if info.data.get('order_type') == 'LIMIT':
            if v is None or v <= 0:
                raise ValueError("A positive price is required for LIMIT orders.")
        return v