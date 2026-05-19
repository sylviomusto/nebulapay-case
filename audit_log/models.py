from django.conf import settings
from django.db import models


class AuditEvent(models.Model):
    """Application-level audit event.

    Stored in the same PostgreSQL database as the application data. Rows
    are purged by `manage.py purge_audit_log` after 90 days (see
    `docs/audit_policy.md`).
    """

    ACTION_CHOICES = [
        ("login", "Login"),
        ("transfer.create", "Transfer created"),
        ("transfer.approve", "Transfer approved"),
        ("transfer.reject", "Transfer rejected"),
        ("user.role_change", "User role changed"),
        ("wallet.topup", "Wallet top-up"),
    ]

    actor = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="audit_events",
    )
    action = models.CharField(max_length=64, choices=ACTION_CHOICES)
    resource_type = models.CharField(max_length=64, blank=True)
    resource_id = models.CharField(max_length=64, blank=True)
    metadata = models.JSONField(default=dict, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        # No indexes on `created_at`; queries are infrequent.
        ordering = ("-created_at",)
