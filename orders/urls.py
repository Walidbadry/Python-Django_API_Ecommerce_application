from django.urls import path
from .views import CheckoutView, CreatePaymentIntentView, OrderListView, stripe_webhook

urlpatterns = [
    path('checkout/', CheckoutView.as_view()),
    path('', OrderListView.as_view()),
    path('create-payment-intent/', CreatePaymentIntentView.as_view()),

]


urlpatterns += [
    path('webhook/', stripe_webhook),
]