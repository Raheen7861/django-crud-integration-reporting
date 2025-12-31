from django.urls import path
from .views import PullExchangeRatesAPIView, LatestExchangeRatesAPIView

urlpatterns = [
    path("exchange-rates/pull", PullExchangeRatesAPIView.as_view()),
    path("exchange-rates/latest", LatestExchangeRatesAPIView.as_view()),
]
