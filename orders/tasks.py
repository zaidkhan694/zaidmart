from celery import shared_task
from django.core.mail import send_mail
from django.conf import settings

@shared_task
def send_order_confirmation_email(email):
    print(settings.EMAIL_HOST_USER, "Email")
    send_mail(
        subject='Order Confirmed',
        message='Your order has been placed successfully',
        from_email=settings.EMAIL_HOST_USER,
        recipient_list=[email]
    )