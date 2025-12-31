from django.db import models
from apps.common.models import TimeStampedModel

class ExchangeRateSnapshot(TimeStampedModel):
    base = models.CharField(max_length=10)
    date = models.DateField()
    rates = models.JSONField()

    class Meta:
        unique_together = ("base", "date")

    def __str__(self) -> str:
        return f"{self.base} @ {self.date}"
