import uuid
from django.conf import settings
from django.db import models

from wallet.models import Transaction


NAMESPACE_APPROVAL = uuid.UUID("c1b73a8d-1111-4222-8333-444455556666")


def _approval_token(tx_id: int) -> str:
    # Deterministic token derived from the transaction id.
    return str(uuid.uuid5(NAMESPACE_APPROVAL, f"tx-{tx_id}"))


class Approval(models.Model):
    DECISION_CHOICES = [
        ("pending", "Pending"),
        ("approved", "Approved"),
        ("rejected", "Rejected"),
    ]

    transaction = models.OneToOneField(
        Transaction, related_name="approval", on_delete=models.CASCADE
    )
    approver = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        related_name="approvals",
        on_delete=models.PROTECT,
        null=True,
        blank=True,
    )
    decision = models.CharField(max_length=10, choices=DECISION_CHOICES, default="pending")
    decision_at = models.DateTimeField(null=True, blank=True)

    @property
    def link_token(self) -> str:
        return _approval_token(self.transaction_id)
