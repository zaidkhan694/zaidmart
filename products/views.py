from django.shortcuts import render
from django.core.cache import cache
from rest_framework.views import APIView
from rest_framework.viewsets import ModelViewSet
from rest_framework.response import Response
from products.models import Product
from .serializers import ProductSerializer

# Create your views here.
# class ProductListAPIView(APIView):
#     def get(self, request):
#         products = Product.objects.all()
#         serializer = ProductSerializer(products, many=True)
#         return Response(serializer.data)

class ProductViewSet(ModelViewSet):
    queryset = Product.objects.filter(is_active=True)
    serializer_class = ProductSerializer
    def list(self, request, *args, **kwargs):
        cached_products = cache.get('product_list')
        if cached_products:
            print("FROM CACHE")
            return Response(cached_products)
        print("FROM DATABASE")
        queryset = self.get_queryset()
        serializer = self.get_serializer(
            queryset,
            many=True
        )
        cache.set(
            'product_list',
            serializer.data,
            timeout=60 * 5
        )
        return Response(serializer.data)
    def retrieve(self, request, *args, **kwargs):
        product_id = kwargs.get("pk")
        cache_key = f"product_{product_id}"
        cached_product = cache.get(cache_key)
        if cached_product:
            print("FROM Cache")
            return Response(cached_product)
        print("FROM DATABASE")
        product = self.get_object()
        serializer = self.get_serializer(product)
        cache.set(cache_key, serializer.data,timeout=60 * 5 )
        return Response(serializer.data)


    
# class ProductDetailAPIView(APIView):
#     def get(self, request, pk):
#         product = Product.objects.get(pk=pk)
#         serializer = ProductSerializer(product)
#         return Response(serializer.data)