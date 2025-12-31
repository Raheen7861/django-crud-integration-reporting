from django.db import models
from apps.common.models import TimeStampedModel
from apps.catalog.models import Product

class Order(TimeStampedModel):
    customer_name = models.CharField(max_length=200)

    def __str__(self) -> str:
        return f"Order #{self.id} - {self.customer_name}"

class OrderItem(TimeStampedModel):
    order = models.ForeignKey(Order, related_name="items", on_delete=models.CASCADE)
    product = models.ForeignKey(Product, on_delete=models.PROTECT)
    quantity = models.PositiveIntegerField()

    @property
    def line_total(self):
        return self.product.price * self.quantity
