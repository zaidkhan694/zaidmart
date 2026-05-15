from django.urls import path
from rest_framework.routers import DefaultRouter
# from .views import AddToCartAPIView
# from .serializers import CartItemViewSet
from .views import CartItemViewSet

router = DefaultRouter()

# router.register('', AddToCartAPIView)

# urlpatterns = [
#     # path('', ProductListAPIView.as_view(), name="products"),
#     # path('<int:pk>/', ProductDetailAPIView.as_view(), name="product-detail"),
#     path('items/', AddToCartAPIView.as_view(), name="add-to-cart"),
#     path('items/<int:pk>/', UpdateCartItemAPIView.as_view(), name="update-product-quantity"),
#     path('items/<int:pk>/', DeleteCartItemAPIView.as_view(), name="remove-product"),


# ]

router.register('items', CartItemViewSet, basename='cart-items')

urlpatterns = router.urls