from fastapi import HTTPException

from app.models.category import Category
from app.repositories.category_repository import CategoryRepository
from app.schemas.category import CategoryCreate


class CategoryService:
    def __init__(self, repo: CategoryRepository):
        self.repo = repo

    def list_all(self):
        return self.repo.list_all()

    def get(self, category_id: int) -> Category:
        category = self.repo.get(category_id)
        if not category:
            raise HTTPException(status_code=404, detail="Categoria não encontrada")
        return category

    def create(self, data: CategoryCreate) -> Category:
        if self.repo.get_by_name(data.name):
            raise HTTPException(status_code=409, detail="Categoria já cadastrada")
        return self.repo.save(Category(**data.model_dump()))

    def delete(self, category_id: int) -> None:
        self.repo.delete(self.get(category_id))