from pydantic import BaseModel, ConfigDict


class ProductEntry(BaseModel):
    name: str
    description: str | None = None
    sku: str | None = None
    barcode: str | None = None
    quantity: int
    model_config = ConfigDict(from_attributes=True)
