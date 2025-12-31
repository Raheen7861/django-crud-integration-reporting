from rest_framework.views import APIView
from rest_framework.response import Response
from django.shortcuts import render
from .services import ReportingService

class RevenuePerDayAPIView(APIView):
    def get(self, request):
        return Response(ReportingService().revenue_per_day())

def dashboard_view(request):
    return render(request, "reporting/dashboard.html")
