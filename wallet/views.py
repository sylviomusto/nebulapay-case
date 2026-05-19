import json
from django.contrib.auth.decorators import login_required
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from django.views.decorators.http import require_http_methods

from accounts.decorators import kyc_required
from . import services
from .models import Transaction


@csrf_exempt
@login_required
@kyc_required
@require_http_methods(["POST"])
def create_transfer_view(request):
    body = json.loads(request.body or "{}")
    tx = services.create_transfer(
        sender=request.user,
        recipient_username=body["recipient"],
        amount=body["amount"],
        currency=body.get("currency", "USD"),
        metadata=body.get("metadata", {}),
    )
    return JsonResponse({"id": tx.id, "status": tx.status, "amount": tx.amount})


@login_required
def my_wallet_view(request):
    w = request.user.wallet
    return JsonResponse(
        {"currency": w.currency, "balance": w.balance, "owner": w.owner.username}
    )


@login_required
def my_transactions_view(request):
    qs = Transaction.objects.filter(sender_wallet__owner=request.user).order_by("-created_at")
    return JsonResponse(
        {
            "results": [
                {
                    "id": t.id,
                    "amount": t.amount,
                    "currency": t.currency,
                    "status": t.status,
                    "recipient": t.recipient_wallet.owner.username,
                    "created_at": t.created_at.isoformat(),
                }
                for t in qs[:200]
            ]
        }
    )
