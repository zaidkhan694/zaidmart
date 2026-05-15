from django.urls import path
from rest_framework.routers import DefaultRouter
# from .views import ProductListAPIView, ProductDetailAPIView
from .views import ProductViewSet

router = DefaultRouter()

router.register('', ProductViewSet)

# urlpatterns = [
#     path('', ProductListAPIView.as_view(), name="products"),
#     path('<int:pk>/', ProductDetailAPIView.as_view(), name="product-detail"),
# ]

urlpatterns = router.urls