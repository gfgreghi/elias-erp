from http import HTTPStatus

from fastapi import FastAPI

from app.routes.storage import storage_router

app = FastAPI()

app.include_router(storage_router)


@app.get('/', status_code=HTTPStatus.OK)
def get_root():
    return {'message': 'hello_world'}
