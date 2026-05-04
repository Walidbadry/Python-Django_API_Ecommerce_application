from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated

from cart.models import Cart
from .models import Order, OrderItem

import uuid
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from .models import Order
import json
from django.http import HttpResponse
from django.views.decorators.csrf import csrf_exempt
from .models import Order
import stripe
import django.conf
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from .models import Order


stripe.api_key = django.conf.settings.STRIPE_SECRET_KEY

#print("KEY:", django.conf.settings.STRIPE_SECRET_KEY)


class CreatePaymentIntentView(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request):
        order_id = request.data.get("order_id")

        try:
            order = Order.objects.get(id=order_id, user=request.user)
        except Order.DoesNotExist:
            return Response({"error": "Order not found"}, status=404)

        if order.status != "pending":
            return Response({"error": "Order already processed"}, status=400)

        intent = stripe.PaymentIntent.create(
            amount=int(order.total_price * 100),
            currency="usd",
            metadata={
                "order_id": str(order.id),
                "user_id": str(request.user.id)
            }
        )

        return Response({
            "client_secret": intent.client_secret
        })


@csrf_exempt
def stripe_webhook(request):
    payload = request.body
    event = json.loads(payload)

    if event['type'] == 'payment_intent.succeeded':
        intent = event['data']['object']

        order_id = intent['metadata']['order_id']

        try:
            order = Order.objects.get(id=order_id)
            order.status = "paid"
            order.save()
        except Order.DoesNotExist:
            pass

    return HttpResponse(status=200)





class CheckoutView(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request):
        cart = Cart.objects.get(user=request.user)

        if not cart.items.exists():
            return Response({"error": "Cart is empty"}, status=400)

        # create order
        order = Order.objects.create(user=request.user)

        total = 0

        # move cart items → order items
        for item in cart.items.all():
            OrderItem.objects.create(
                order=order,
                product=item.product,
                quantity=item.quantity,
                price=item.product.price
            )

            total += item.product.price * item.quantity

        order.total_price = total
        order.save()

        # clear cart
        cart.items.all().delete()

        return Response({
            "message": "Order created successfully",
            "order_id": order.id,
            "total": total
        })

from rest_framework import generics
from .models import Order
from .serializers import OrderSerializer
from rest_framework.permissions import IsAuthenticated


class OrderListView(generics.ListAPIView):
    serializer_class = OrderSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return Order.objects.filter(user=self.request.user)