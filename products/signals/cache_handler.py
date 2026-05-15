from django.core.cache import cache
from django.db.models.signals import post_save, post_delete
from django.dispatch import receiver
from ..models import Product

@receiver([post_save, post_delete], sender=Product)
def invalidate_product_list_cache(sender, instance, **kwargs):
    # Deletes keys like 'product_list_page_1', 'product_list_category_shoes', etc.
    # Note: cache.delete_pattern() requires django-redis backend
    print("Delete Cache")
    cache.delete_pattern("product_list_*") 