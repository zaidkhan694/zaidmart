from django.contrib import admin
from .models import Order, OrderItem, Wishlist

class OrderItemInline(admin.TabularInline):
    model = OrderItem
    extra = 1

class OrderAdmin(admin.ModelAdmin):
    inlines = [OrderItemInline]
    list_display = ['id', 'user', 'total_amount', 'status', 'created_at']


# admin.site.register(Order)
# admin.site.register(OrderItem)
admin.site.register(Order, OrderAdmin)
admin.site.register(Wishlist)
