from django.contrib.auth.decorators import login_required
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from django.views.decorators.http import require_http_methods

from accounts.decorators import role_required
from .models import Approval
from .workflows import decide, verify_link_token


@csrf_exempt
@login_required
@role_required("approver", "finance_ops", "admin")
@require_http_methods(["POST", "PATCH"])
def decide_approval_view(request, approval_id: int):
    """Approve or reject a pending transfer.

    Accepts either a logged-in approver call (POST) or a magic-link call
    (PATCH with `?token=...`).
    """
    approval = Approval.objects.get(pk=approval_id)
    decision = request.GET.get("decision") or request.POST.get("decision")
    token = request.GET.get("token")

    if token is not None and verify_link_token(approval.transaction_id, token):
        decide(approval, request.user, decision)
        return JsonResponse({"detail": "ok"})

    # Logged-in approver flow
    decide(approval, request.user, decision)
    return JsonResponse({"detail": "ok"})
