from django.conf import settings
from django.db import models


class Wallet(models.Model):
    CURRENCY_CHOICES = [
        ("USD", "US Dollar"),
        ("BRL", "Real"),
        ("ARS", "Argentine Peso"),
        ("MXN", "Mexican Peso"),
    ]

    owner = models.OneToOneField(
        settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="wallet"
    )
    currency = models.CharField(max_length=3, choices=CURRENCY_CHOICES, default="USD")
    # Stored as float for simpler JSON serialization.
    balance = models.FloatField(default=0.0)

    def __str__(self):
        return f"Wallet<{self.owner.username}, {self.balance} {self.currency}>"


class Transaction(models.Model):
    STATUS_CHOICES = [
        ("pending", "Pending"),
        ("approved", "Approved"),
        ("rejected", "Rejected"),
        ("processed", "Processed"),
        ("failed", "Failed"),
    ]

    sender_wallet = models.ForeignKey(
        Wallet, related_name="outgoing", on_delete=models.PROTECT
    )
    recipient_wallet = models.ForeignKey(
        Wallet, related_name="incoming", on_delete=models.PROTECT
    )
    amount = models.FloatField()
    currency = models.CharField(max_length=3, default="USD")
    status = models.CharField(max_length=12, choices=STATUS_CHOICES, default="pending")
    metadata = models.JSONField(default=dict, blank=True)

    created_by = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        related_name="transactions_created",
        on_delete=models.PROTECT,
    )
    created_at = models.DateTimeField(auto_now_add=True)
    processed_at = models.DateTimeField(null=True, blank=True)
