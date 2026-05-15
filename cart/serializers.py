from rest_framework.generics import UpdateAPIView
from rest_framework.generics import DestroyAPIView
from rest_framework.permissions import IsAuthenticated
from rest_framework import serializers
from products.models import Product
from .models import CartItem

class CartItemCreateSerializer(serializers.Serializer):
    id = serializers.IntegerField()
    product_id = serializers.IntegerField()
    quantity = serializers.IntegerField(min_value=1)

    def validate_product_id(self, value):
        if not Product.objects.filter(id=value, is_active=True).exists():
            raise serializers.ValidationError("Invalid product")
        return value


class CartItemUpdateSerializer(serializers.ModelSerializer):
    class Meta:
        model = CartItem
        fields = ['quantity']  

# class AddToCartSerializer(serializers.ModelSerializer):
#     id = serializers.IntegerField()
#     product_id = serializers.IntegerField()
#     quantity = serializers.IntegerField(min_value=1)
#     def validate_product_id(self, value):
#         if not Product.objects.filter(id=value, is_active=True).exists():
#             raise serializers.ValidationError("Invalid product")
#         return value
#     class Meta:
#         model = CartItem
#         fields = ['id', 'product_id', 'quantity']

    
# class UpdateCartItemSerializer(serializers.ModelSerializer):
#     class Meta:
#         model = CartItem
#         fields = ['quantity']


# class UpdateCartItemAPIView(UpdateAPIView):
#     permission_classes = [IsAuthenticated]
#     serializer_class = UpdateCartItemSerializer

#     def get_queryset(self):
#         return CartItem.objects.filter(cart__user=self.request.user)
    
# class DeleteCartItemAPIView(DestroyAPIView):
#     permission_classes = [IsAuthenticated]

#     def get_queryset(self):
#         return CartItem.objects.filter(cart__user=self.request.user)
