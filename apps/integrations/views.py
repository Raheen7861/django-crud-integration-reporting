from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status

from .clients import ExchangeRateClient
from .repositories import ExchangeRateRepository
from .services import ExchangeRateService

class PullExchangeRatesAPIView(APIView):
    def post(self, request):
        base = request.query_params.get("base", "USD").upper()
        service = ExchangeRateService(client=ExchangeRateClient(), repo=ExchangeRateRepository())
        snapshot = service.pull_and_store_latest(base=base)
        return Response(
            {"id": snapshot.id, "base": snapshot.base, "date": str(snapshot.date), "rates_count": len(snapshot.rates)},
            status=status.HTTP_201_CREATED,
        )

class LatestExchangeRatesAPIView(APIView):
    def get(self, request):
        base = request.query_params.get("base", "USD").upper()
        repo = ExchangeRateRepository()
        snapshot = repo.latest(base=base)
        if not snapshot:
            return Response({"detail": "No snapshot found. Call pull endpoint first."}, status=404)
        return Response({"base": snapshot.base, "date": str(snapshot.date), "rates": snapshot.rates})
