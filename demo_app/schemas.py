
from decimal import Decimal

from pydantic import BaseModel, Field


class OrderCreate(BaseModel):
    customer_name: str = Field(min_length=2, max_length=100)
    item_name: str = Field(min_length=2, max_length=100)
    quantity: int = Field(gt=0)
    unit_price: Decimal = Field(gt=0)


class OrderResponse(BaseModel):
    order_id: int
    customer_name: str
    item_name: str
    quantity: int
    unit_price: Decimal
    total_amount: Decimal


class InvoiceResponse(BaseModel):
    invoice_id: str
    order_id: int
    customer_name: str
    item_name: str
    quantity: int
    total_amount: Decimal
