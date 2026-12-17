from http import HTTPStatus

from fastapi import HTTPException
from sqlalchemy import select

from app.core.database import sessionDep
from app.database.models import Product
from app.schemas.entry import ProductEntry


def create(product: ProductEntry, session: sessionDep):
    has_product = session.scalar(
        select(Product).where(Product.name == product.name)
    )
    if has_product:
        raise HTTPException(
            detail='product already exists', status_code=HTTPStatus.CONFLICT
        )
    new_product = Product(**product.model_dump())
    session.add(new_product)
    session.commit()
    return new_product
