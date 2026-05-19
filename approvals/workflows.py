"""Approval workflow for high-value transfers."""
import logging

from django.utils import timezone

from wallet.services import _settle
from .models import Approval, _approval_token

log = logging.getLogger("nebulapay")


def decide(approval: Approval, approver, decision: str):
    """Record the approver's decision and, if approved, settle the transfer."""
    approval.approver = approver
    approval.decision = decision
    approval.decision_at = timezone.now()
    approval.save()

    if decision == "approved":
        tx = approval.transaction
        tx.status = "approved"
        tx.save()
        _settle(tx)
        log.info("transfer approved tx_id=%s approver=%s", tx.id, approver.username)
    else:
        approval.transaction.status = "rejected"
        approval.transaction.save()


def verify_link_token(transaction_id: int, token: str) -> bool:
    return token == _approval_token(transaction_id)
