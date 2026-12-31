from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.repositories.product_repository import ProductRepository
from app.schemas.product import ProductCreate, ProductOut, ProductUpdate
from app.services.product_service import ProductService

router = APIRouter(prefix="/products", tags=["Products"])


def get_service(db: Session = Depends(get_db)) -> ProductService:
    return ProductService(ProductRepository(db))


@router.get("", response_model=list[ProductOut])
def list_products(service: ProductService = Depends(get_service)):
    return service.list_all()


@router.get("/{product_id}", response_model=ProductOut)
def get_product(product_id: int, service: ProductService = Depends(get_service)):
    return service.get(product_id)


@router.post("", response_model=ProductOut, status_code=201)
def create_product(data: ProductCreate, service: ProductService = Depends(get_service)):
    return service.create(data)


@router.patch("/{product_id}", response_model=ProductOut)
def update_product(product_id: int, data: ProductUpdate, service: ProductService = Depends(get_service)):
    return service.update(product_id, data)


@router.delete("/{product_id}", status_code=204)
def delete_product(product_id: int, service: ProductService = Depends(get_service)):
    service.delete(product_id)