from http import HTTPStatus

from fastapi import APIRouter

from app.core.database import sessionDep
from app.database.crud import products
from app.schemas.entry import ProductEntry
from app.schemas.response import ProductResponse
from app.services.rules_products import validate_product_create

storage_router = APIRouter(prefix='/storage', tags=['Storage'])


@storage_router.post(
    '/{unit_id}/products',
    status_code=HTTPStatus.CREATED,
    response_model=ProductResponse,
)
def create_product(
    unit_id: int,
    product: ProductEntry,
    session: sessionDep,
):
    validate_product_create(product)
    new_product = products.create(product, session)
    return new_product
