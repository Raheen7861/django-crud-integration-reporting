from django.db import models
from apps.common.models import TimeStampedModel

class Product(TimeStampedModel):
    name = models.CharField(max_length=200, unique=True)
    price = models.DecimalField(max_digits=12, decimal_places=2)

    def __str__(self) -> str:
        return f"{self.name} ({self.price})"
