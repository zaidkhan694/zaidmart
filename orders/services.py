from django.db import transaction

from .tasks import send_order_confirmation_email
from .models import Order, OrderItem
from cart.models import Cart

def order_excecution(user, address):
    cart = Cart.objects.prefetch_related("items__product").get(user=user)
    print(cart, "cart")
    if not cart.items.exists():
        raise ValueError("Cart is empty")
    
    with transaction.atomic():
        order = Order.objects.create(user=user, address=address, total_amount=0)
        total = 0

        for item in cart.items.all():
            product = item.product
            if product.stock < item.quantity:
                raise ValueError(f"{product.name} out of stock")
            product.stock -= item.quantity
            product.save()
            OrderItem.objects.create(order=order, product=product, quantity=item.quantity, price=product.price)
            total += product.price * item.quantity 
        order.total_amount = total
        order.save()
        cart.items.all().delete()
        send_order_confirmation_email.delay(user.email)
    return order