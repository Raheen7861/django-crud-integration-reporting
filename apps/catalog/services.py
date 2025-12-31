from dataclasses import dataclass
from decimal import Decimal
from .repositories import ProductRepository
from .models import Product

@dataclass(frozen=True)
class ProductService:
    repo: ProductRepository

    def create_product(self, name: str, price: Decimal) -> Product:
        return self.repo.create(name=name, price=price)

    def update_product(self, product: Product, **data) -> Product:
        return self.repo.update(product, **data)
