from dataclasses import dataclass
from django.db.models import Sum, F, DecimalField, ExpressionWrapper
from django.db.models.functions import TruncDate
from apps.orders.models import OrderItem

@dataclass(frozen=True)
class ReportingService:
    def revenue_per_day(self):
        line_total_expr = ExpressionWrapper(
            F("product__price") * F("quantity"),
            output_field=DecimalField(max_digits=12, decimal_places=2),
        )

        qs = (
            OrderItem.objects
            .select_related("order", "product")
            .annotate(day=TruncDate("order__created_at"))
            .values("day")
            .annotate(revenue=Sum(line_total_expr))
            .order_by("day")
        )

        labels = [str(r["day"]) for r in qs]
        values = [float(r["revenue"] or 0) for r in qs]
        return {"labels": labels, "values": values}
