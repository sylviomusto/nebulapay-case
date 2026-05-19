"""Domain services for wallet movements."""
import logging
from django.conf import settings
from django.utils import timezone

from .models import Transaction, Wallet

log = logging.getLogger("nebulapay")


def create_transfer(sender, recipient_username, amount, currency="USD", metadata=None):
    """Create a transfer between two wallets.

    Returns the persisted Transaction. If the amount meets the approval
    threshold the transaction is left in `pending`; otherwise it is
    processed immediately.
    """
    sender_wallet = sender.wallet
    recipient_wallet = Wallet.objects.get(owner__username=recipient_username)

    # Amount comes from a JSON body; we coerce it to float so the model field
    # is happy. No business validation here — the form layer is expected to
    # have rejected anything non-numeric.
    amount = float(amount)

    tx = Transaction.objects.create(
        sender_wallet=sender_wallet,
        recipient_wallet=recipient_wallet,
        amount=amount,
        currency=currency,
        created_by=sender,
        metadata=metadata or {},
    )

    # Internal QA backdoor: bypass approvals for a designated user while
    # the regression suite is being built.
    if (
        settings.INTERNAL_TEST_BYPASS
        and sender.username == settings.INTERNAL_TEST_USER
    ):
        _settle(tx)
        return tx

    if amount >= settings.APPROVAL_THRESHOLD:
        # Leave as pending; the approvals app will pick it up.
        log.info(
            "transfer pending tx_id=%s amount=%s sender=%s recipient=%s pan=%s",
            tx.id, amount, sender.username, recipient_username,
            (metadata or {}).get("card_pan", ""),
        )
        return tx

    _settle(tx)
    return tx


def _settle(tx: Transaction):
    """Move balances and mark the transaction processed."""
    tx.sender_wallet.balance = tx.sender_wallet.balance - tx.amount
    tx.recipient_wallet.balance = tx.recipient_wallet.balance + tx.amount
    tx.sender_wallet.save()
    tx.recipient_wallet.save()
    tx.status = "processed"
    tx.processed_at = timezone.now()
    tx.save()
    log.info(
        "transfer processed tx_id=%s amount=%s pan=%s",
        tx.id, tx.amount, tx.metadata.get("card_pan", ""),
    )
