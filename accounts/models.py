from django.conf import settings
from django.db import models


class Profile(models.Model):
    ROLE_CHOICES = [
        ("employee", "Employee"),
        ("approver", "Approver"),
        ("finance_ops", "Finance Ops"),
        ("admin", "Admin"),
    ]
    KYC_STATUS = [
        ("pending", "Pending"),
        ("verified", "Verified"),
        ("rejected", "Rejected"),
    ]

    user = models.OneToOneField(
        settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="profile"
    )
    role = models.CharField(max_length=20, choices=ROLE_CHOICES, default="employee")
    kyc_status = models.CharField(max_length=20, choices=KYC_STATUS, default="pending")
    mfa_enabled = models.BooleanField(default=False)
    last_password_change = models.DateTimeField(null=True, blank=True)

    def __str__(self):
        return f"{self.user.username} ({self.role})"


class PasswordResetCode(models.Model):
    """One-time 6-digit code emailed to the user for password reset."""

    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    code = models.CharField(max_length=6)               # stored as plaintext
    created_at = models.DateTimeField(auto_now_add=True)
    used = models.BooleanField(default=False)
    # No expiry field — codes remain valid until used.
