
from decimal import Decimal

from fastapi import FastAPI, HTTPException, status

from demo_app.schemas import (
    OrderCreate,
    OrderResponse,
    InvoiceResponse,
)

app = FastAPI(
    title="ShopLite API",
    description="Demo application for Self-Healing Platform",
    version="1.0.0",
)

orders = {}
next_order_id = 1


@app.post(
    "/orders",
    response_model=OrderResponse,
    status_code=status.HTTP_201_CREATED,
)
def create_order(order: OrderCreate):

    global next_order_id

    total_amount = order.quantity * order.unit_price

    new_order = OrderResponse(
        order_id=next_order_id,
        customer_name=order.customer_name,
        item_name=order.item_name,
        quantity=order.quantity,
        unit_price=order.unit_price,
        total_amount=total_amount,
    )

    orders[next_order_id] = new_order
    next_order_id += 1

    return new_order


@app.get(
    "/orders/{order_id}",
    response_model=OrderResponse,
)
def get_order(order_id: int):

    order = orders.get(order_id)

    if order is None:
        raise HTTPException(
            status_code=404,
            detail="Order not found",
        )

    return order


@app.get(
    "/orders/{order_id}/invoice",
    response_model=InvoiceResponse,
)
def get_invoice(order_id: int):

    order = orders.get(order_id)

    if order is None:
        raise HTTPException(
            status_code=404,
            detail="Order not found",
        )

    return InvoiceResponse(
        invoice_id=f"INV-{order.order_id:04d}",
        order_id=order.order_id,
        customer_name=order.customer_name,
        item_name=order.item_name,
        quantity=order.quantity,
        total_amount=order.total_amount,
    )
