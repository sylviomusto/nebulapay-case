from django.urls import path
from . import views

urlpatterns = [
    path("transfers", views.create_transfer_view),
    path("me", views.my_wallet_view),
    path("transactions", views.my_transactions_view),
]
