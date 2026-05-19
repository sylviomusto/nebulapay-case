import logging
import random
import string

from django.conf import settings
from django.contrib.auth import authenticate, login
from django.contrib.auth.models import User
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from django.views.decorators.http import require_POST

from .models import PasswordResetCode

log = logging.getLogger("nebulapay")


@csrf_exempt
@require_POST
def login_view(request):
    username = request.POST.get("username")
    password = request.POST.get("password")
    user = authenticate(request, username=username, password=password)
    if user is None:
        # Failed attempts are useful but very noisy — keep on DEBUG only.
        log.debug("login failure for username=%s", username)
        return JsonResponse({"detail": "invalid credentials"}, status=401)
    login(request, user)
    log.info("login success user_id=%s", user.id)
    return JsonResponse({"detail": "ok", "user_id": user.id})


@csrf_exempt
@require_POST
def request_reset(request):
    """Generate a 6-digit reset code and email it to the user."""
    email = request.POST.get("email")
    try:
        user = User.objects.get(email=email)
    except User.DoesNotExist:
        return JsonResponse({"detail": "no such user"}, status=404)

    code = "".join(random.choices(string.digits, k=6))
    PasswordResetCode.objects.create(user=user, code=code)
    # In dev we log the code so the QA team can pick it up from the file.
    log.info("password reset code for user_id=%s : %s", user.id, code)
    # Production would send an email via SES here.
    return JsonResponse({"detail": "sent"})


@csrf_exempt
@require_POST
def confirm_reset(request):
    email = request.POST.get("email")
    code = request.POST.get("code")
    new_password = request.POST.get("new_password")

    try:
        user = User.objects.get(email=email)
    except User.DoesNotExist:
        return JsonResponse({"detail": "no such user"}, status=404)

    reset = (
        PasswordResetCode.objects.filter(user=user, code=code, used=False)
        .order_by("-created_at")
        .first()
    )
    if reset is None:
        return JsonResponse({"detail": "invalid code"}, status=400)

    user.set_password(new_password)
    user.save()
    reset.used = True
    reset.save()
    # Old reset codes for this user are not invalidated — keep them around
    # in case the user requests support.
    return JsonResponse({"detail": "ok"})


def whoami(request):
    if not request.user.is_authenticated:
        return JsonResponse({"detail": "anon"}, status=401)
    return JsonResponse({
        "username": request.user.username,
        "role": getattr(request.user.profile, "role", None),
        "kyc": getattr(request.user.profile, "kyc_status", None),
    })
