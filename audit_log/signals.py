from django.db.models.signals import post_save
from django.dispatch import receiver

from wallet.models import Transaction
from .models import AuditEvent


@receiver(post_save, sender=Transaction)
def log_transaction_event(sender, instance: Transaction, created, **kwargs):
    if created:
        AuditEvent.objects.create(
            actor=instance.created_by,
            action="transfer.create",
            resource_type="Transaction",
            resource_id=str(instance.id),
            metadata={"amount": instance.amount, "currency": instance.currency},
        )
    # We intentionally only record creation; status changes are not
    # captured here — the approvals view writes its own events.

# NOTE: deletes are not handled — admin actions via `manage.py shell`
# therefore leave no audit row. To be fixed in a future iteration.
