from django.db.models.signals import post_save
from django.dispatch import receiver
from django.contrib.auth import get_user_model
from .models import VendorProfile

User = get_user_model()

@receiver(post_save, sender=User)
def create_vendor_profile(sender, instance, created, **kwargs):
    print("Triggered.")
    if created:
        VendorProfile.objects.create(user=instance)