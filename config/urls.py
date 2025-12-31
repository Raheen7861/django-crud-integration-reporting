from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path("admin/", admin.site.urls),
    path("api/catalog/", include("apps.catalog.urls")),
    path("api/orders/", include("apps.orders.urls")),
    path("api/integrations/", include("apps.integrations.urls")),
    path("api/reporting/", include("apps.reporting.urls")),
]
