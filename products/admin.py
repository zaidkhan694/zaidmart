from django.contrib import admin
from .models import Product, ProductImage, Category

class ProductAdmin(admin.ModelAdmin):
    list_display = ['id', 'name', 'price', 'stock', 'is_active', 'created_at']
    search_fields = ['name', 'description']
    list_filter = ['is_active', 'category', 'created_at']
    list_editable = ['price', 'stock', 'is_active']
    readonly_fields = ['created_at']
    def get_queryset(self, request):
        qs = super().get_queryset(request)
        if request.user.role == 'vendor':
            return qs.filter(vendor=request.user)
        return qs
    def has_change_permission(self, request, obj=None):
        if request.user.role == 'vendor':
            return obj is None or obj.vendor == request.user
        return True

# admin.site.register(Product)
admin.site.register(ProductImage)
admin.site.register(Category)
admin.site.register(Product, ProductAdmin)

