from rest_framework.routers import DefaultRouter
from .views import CreateOrderAPIView, OrderViewSet

router = DefaultRouter()
router.register('', CreateOrderAPIView, basename='orders')
router.register('all', OrderViewSet, basename="all_orders")


urlpatterns = router.urls