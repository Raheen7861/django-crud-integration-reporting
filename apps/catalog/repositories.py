from .models import Product

class ProductRepository:
    def list(self):
        return Product.objects.all().order_by("id")

    def get_by_id(self, product_id: int) -> Product:
        return Product.objects.get(id=product_id)

    def create(self, **data) -> Product:
        return Product.objects.create(**data)

    def update(self, product: Product, **data) -> Product:
        for k, v in data.items():
            setattr(product, k, v)
        product.save(update_fields=list(data.keys()) + ["updated_at"])
        return product

    def delete(self, product: Product) -> None:
        product.delete()
