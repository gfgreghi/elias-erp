from datetime import datetime

from pydantic import BaseModel


class ProductResponse(BaseModel):
    id: int
    name: str
    description: str | None = None
    sku: str | None = None
    barcode: str | None = None
    quantity: int
    created_at: datetime
    updated_at: datetime
