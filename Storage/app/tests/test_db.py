from dataclasses import asdict

from sqlalchemy import select

from app.database.models import Product


def test_create_product(session, mock_db_time):
    with mock_db_time(model=Product) as time:
        new_product = Product(name='Batata', quantity=10)
        session.add(new_product)
        session.commit()

    product = session.scalar(select(Product).where(Product.name == 'Batata'))
    assert asdict(product) == {
        'id': 1,
        'name': 'Batata',
        'description': None,
        'quantity': 10,
        'sku': None,
        'barcode': None,
        'created_at': time,
        'updated_at': time,
    }
