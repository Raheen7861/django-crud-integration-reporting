from rest_framework import viewsets
from .models import Product
from .serializers import ProductSerializer
from .repositories import ProductRepository
from .services import ProductService

class ProductViewSet(viewsets.ModelViewSet):
    queryset = Product.objects.all().order_by("id")
    serializer_class = ProductSerializer

    def perform_create(self, serializer):
        service = ProductService(repo=ProductRepository())
        product = service.create_product(**serializer.validated_data)
        serializer.instance = product
