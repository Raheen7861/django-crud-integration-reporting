from django.urls import path
from .views import RevenuePerDayAPIView, dashboard_view

urlpatterns = [
    path("revenue-per-day", RevenuePerDayAPIView.as_view()),
    path("dashboard", dashboard_view),
]
