from http import HTTPStatus

import pytest

from app.database.models import Product


@pytest.mark.integration
@pytest.mark.post_product
def test_post_product_with_name_and_quantity_return_product_data(
    client, mock_db_time
):
    with mock_db_time(model=Product) as time:
        response = client.post(
            '/storage/1/products',
            json={
                'name': 'potato',
                'quantity': 10,
            },
        )

        assert response.status_code == HTTPStatus.CREATED
        assert response.json() == {
            'id': 1,
            'name': 'potato',
            'description': None,
            'sku': None,
            'barcode': None,
            'quantity': 10,
            'created_at': time.isoformat(),
            'updated_at': time.isoformat(),
        }


@pytest.mark.integration
@pytest.mark.get_product
@pytest.mark.xfail(reason='This Endpoint have not been implemented yet')
def test_get_product_by_id(post_product, client):
    created_product, time = post_product
    created_product = created_product.json()
    response = client.get(
        '/storage/1/products/1',
    )
    assert response.status_code == HTTPStatus.OK
    assert response.json() == {
        'id': created_product['id'],
        'name': 'potato',
        'description': 'this is just a potato',
        'sku': 'POT-001-BR',
        'barcode': '123123123',
        'quantity': 10,
        'created_at': time.isoformat(),
        'updated_at': time.isoformat(),
    }


@pytest.mark.integration
@pytest.mark.post_product
def test_post_product_with_all_fields_return_product_data(
    client, mock_db_time
):
    with mock_db_time(model=Product) as time:
        response = client.post(
            '/storage/1/products',
            json={
                'name': 'potato',
                'description': 'this is just a potato',
                'sku': 'POT-001-BR',
                'barcode': '123123123',
                'quantity': 10,
            },
        )

        assert response.status_code == HTTPStatus.CREATED
        assert response.json() == {
            'id': 1,
            'name': 'potato',
            'description': 'this is just a potato',
            'sku': 'POT-001-BR',
            'barcode': '123123123',
            'quantity': 10,
            'created_at': time.isoformat(),
            'updated_at': time.isoformat(),
        }


@pytest.mark.integration
@pytest.mark.post_product
def test_post_product_with_invalid_description_will_raise_status_code_400(
    client,
):
    response = client.post(
        '/storage/1/products',
        json={
            'name': 'potato',
            'description': 'a' * 251,
            'quantity': 10,
        },
    )
    assert response.status_code == HTTPStatus.BAD_REQUEST
    assert response.json() == {
        'detail': 'Description length cannot be more than 250 characters.'
    }


@pytest.mark.integration
@pytest.mark.post_product
def test_post_product_with_a_blank_required_field_will_raise_status_code_422(
    client,
):
    response = client.post(
        '/storage/1/products',
        json={
            'description': 'this dont have description cuz it dont have name',
            'quantity': 10,
        },
    )
    assert response.status_code == HTTPStatus.UNPROCESSABLE_ENTITY


@pytest.mark.integration
@pytest.mark.post_product
@pytest.mark.parametrize('invalid_argument', [0, -1])
def test_post_product_with_invalid_quantity_will_raise_code_400(
    client, invalid_argument
):
    response = client.post(
        '/storage/1/products',
        json={
            'name': 'batata',
            'description': 'potato but in portuguese',
            'quantity': invalid_argument,
        },
    )
    assert response.status_code == HTTPStatus.BAD_REQUEST
