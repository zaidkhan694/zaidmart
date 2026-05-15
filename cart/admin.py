from django.contrib import admin
from .models import Cart, CartItem


class CartItemAdmin(admin.ModelAdmin):
    list_display = ['id', 'cart', 'product', 'quantity']
    search_fields = ['cart', 'quantity']
    # list_filter = ['is_active', 'category', 'created_at']
    list_editable = ['cart', 'product', 'quantity']
    # readonly_fields = ['created_at']
    # def get_queryset(self, request):
    #     qs = super().get_queryset(request)
    #     if request.user.role == 'vendor':
    #         return qs.filter(vendor=request.user)
    #     return qs
    # def has_change_permission(self, request, obj=None):
    #     if request.user.role == 'vendor':
    #         return obj is None or obj.vendor == request.user
    #     return True

admin.site.register(Cart)
admin.site.register(CartItem, CartItemAdmin)
