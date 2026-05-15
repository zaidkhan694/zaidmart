from rest_framework.viewsets import ViewSet
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from .serializers import OrderSerializer
from rest_framework.viewsets import ReadOnlyModelViewSet
from .services import order_excecution
from .models import Order


# Create your views here.
class CreateOrderAPIView(ViewSet):
    permission_classes = [IsAuthenticated]
    serializer_class = OrderSerializer 
    def create(self, request):
        address = request.data.get('address')
        order = order_excecution(request.user, address)
        return Response({
            "message": "Order placed successfully",
            "order_id": order.id
        })
class OrderViewSet(ReadOnlyModelViewSet):
    serializer_class = OrderSerializer
    permission_classes = [IsAuthenticated]
    def get_queryset(self):
        return Order.objects.filter(user=self.request.user).prefetch_related('items')
    # def list(self):
    #     order_list = Order.objects.all()
    #     return Response(order_list)

# class GetOrdersInfo(ViewSet):
    # permission_classes = [IsAuthenticated]
    # def list(self):
    #     order_list = Order.objects.all()
    #     return Response(order_list)


