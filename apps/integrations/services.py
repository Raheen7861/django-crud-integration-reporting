# apps/integrations/services.py
from dataclasses import dataclass
from datetime import date as dt_date
from rest_framework.exceptions import ValidationError

from .clients import ExchangeRateClient
from .repositories import ExchangeRateRepository


@dataclass(frozen=True)
class ExchangeRateService:
    client: ExchangeRateClient
    repo: ExchangeRateRepository

    def pull_and_store_latest(self, base: str):
        data = self.client.fetch_latest(base=base)

        snapshot_date_raw = data.get("date")
        rates = data.get("rates")

        if not snapshot_date_raw or not isinstance(rates, dict):
            # This prevents KeyError and gives a clear API response
            raise ValidationError(
                {"detail": "Exchange rate provider returned unexpected response.", "raw": data}
            )

        snapshot_date = dt_date.fromisoformat(snapshot_date_raw)
        return self.repo.upsert_snapshot(base=base, date=snapshot_date, rates=rates)
