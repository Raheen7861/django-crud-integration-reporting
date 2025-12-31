from .models import ExchangeRateSnapshot

class ExchangeRateRepository:
    def upsert_snapshot(self, base: str, date, rates: dict) -> ExchangeRateSnapshot:
        obj, _ = ExchangeRateSnapshot.objects.update_or_create(
            base=base,
            date=date,
            defaults={"rates": rates},
        )
        return obj

    def latest(self, base: str) -> ExchangeRateSnapshot | None:
        return ExchangeRateSnapshot.objects.filter(base=base).order_by("-date").first()
