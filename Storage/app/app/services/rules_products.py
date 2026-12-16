from http import HTTPStatus

from fastapi import HTTPException

from app.schemas.entry import ProductEntry


def validate_product_create(product: ProductEntry):
    if product.description:
        DESCRIPTION_MAX_LENGTH = 250
        description_has_max_length = (
            len(product.description) <= DESCRIPTION_MAX_LENGTH
        )
        if not description_has_max_length:
            raise HTTPException(
                detail=''
                'Description length cannot be more than 250 characters.',
                status_code=HTTPStatus.BAD_REQUEST,
            )
    quantity_is_more_than_zero = product.quantity > 0
    if not quantity_is_more_than_zero:
        raise HTTPException(
            detail='Quantity cannot be equal or less than zero.',
            status_code=HTTPStatus.BAD_REQUEST,
        )

