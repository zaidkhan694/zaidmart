from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from django.shortcuts import get_object_or_404
from .models import Cart, CartItem
from products.models import Product
from .serializers import CartItemCreateSerializer, CartItemUpdateSerializer
from rest_framework.viewsets import ModelViewSet

class CartItemViewSet(ModelViewSet):
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return CartItem.objects.filter(cart__user=self.request.user)
    
    def get_serializer_class(self):
        if self.action == 'create':
            return CartItemCreateSerializer
        elif self.action in ['update', 'partial_update']:
            return CartItemUpdateSerializer
        return CartItemCreateSerializer  # default (for list/retrieve you can adjust later)

    def perform_create(self, serializer):
        product = get_object_or_404(
            Product,
            id=serializer.validated_data['product_id']
        )

        cart, _ = Cart.objects.get_or_create(user=self.request.user)

        item, created = CartItem.objects.get_or_create(
            cart=cart,
            product=product,
            defaults={'quantity': serializer.validated_data['quantity']}
        )

        if not created:
            item.quantity += serializer.validated_data['quantity']
            item.save()
        else:
            serializer.save(cart=cart, product=product)

# Create your views here.
# class AddToCartAPIView(APIView):
#     permission_classes = [IsAuthenticated]
#     serializer_class = AddToCartSerializer

#     def get(self, request):
#         cart_items = CartItem.objects.all()
#         serializer = AddToCartSerializer(cart_items, many=True)
#         return Response(serializer.data)

#     def post(self, request):
#         serializer = AddToCartSerializer(data=request.data)
#         serializer.is_valid(raise_exception=True)

#         product = get_object_or_404(Product, id=serializer.validated_data['product_id'])
#         print(product, "is_product")
#         qty = serializer.validated_data['quantity']

#         cart, _ = Cart.objects.get_or_create(user=request.user)

#         item, created = CartItem.objects.get_or_create(
#             cart=cart, product=product,
#             defaults={'quantity': qty}
#         )

#         if not created:
#             item.quantity += qty
#             item.save()

#         return Response({"message": "Added to cart"})
    
#     # def patch(self, request):
#     #     serializer = UpdateCartItemAPIView(data = request.data)
    #     serializer.is_valid(raise_exception=True)

# class CartItemViewSet(ModelViewSet):
#     serializer_class = AddToCartSerializer

# class CartItemDeleteUpdateViewSet(ModelViewSet):
#     serializer_class = UpdateCartItemSerializer 
#     def get_queryset(self):
#         return CartItem.objects.filter(cart__user=self.request.user)



