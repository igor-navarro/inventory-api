from fastapi import HTTPException

from app.models.product import Product
from app.repositories.product_repository import ProductRepository
from app.schemas.product import ProductCreate, ProductUpdate


class ProductService:
    def __init__(self, repo: ProductRepository):
        self.repo = repo

    def list_all(self):
        return self.repo.list_all()

    def get(self, product_id: int) -> Product:
        product = self.repo.get(product_id)
        if not product:
            raise HTTPException(status_code=404, detail="Produto não encontrado")
        return product

    def create(self, data: ProductCreate) -> Product:
        if self.repo.get_by_sku(data.sku):
            raise HTTPException(status_code=409, detail="SKU já cadastrado")
        return self.repo.save(Product(**data.model_dump()))

    def update(self, product_id: int, data: ProductUpdate) -> Product:
        product = self.get(product_id)
        for field, value in data.model_dump(exclude_unset=True).items():
            setattr(product, field, value)
        return self.repo.save(product)

    def delete(self, product_id: int) -> None:
        self.repo.delete(self.get(product_id))