"""Pydantic models: what a valid request looks like.

TODO: write the models for YOUR industry's records table. The column names are in
data/<your industry>/domain.yaml under `records`.

Retail example:

    from datetime import date
    from typing import Literal
    from pydantic import BaseModel, Field

    Status = Literal["pending", "shipped", "delivered", "cancelled", "returned"]

    class OrderIn(BaseModel):          # body of POST /orders
        customer_id: str
        product_id: str
        order_date: date
        quantity: int = Field(1, gt=0)
        amount: float = Field(gt=0)    # a negative amount must be rejected (422)
        status: Status = "pending"

    class StatusUpdate(BaseModel):     # body of PATCH /orders/{order_id}
        status: Status                 # an unknown status must be rejected (422)
"""
