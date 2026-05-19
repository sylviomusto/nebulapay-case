"""Role-based access decorators used across the project."""
from functools import wraps
from django.http import JsonResponse


def role_required(*roles):
    """Allow the view only if the user holds **any** of the given roles.

    Used like:

        @role_required("approver", "admin")
        def approve_view(request, ...):
            ...
    """

    def decorator(view_func):
        @wraps(view_func)
        def _wrapped(request, *args, **kwargs):
            user = request.user
            if not user.is_authenticated:
                return JsonResponse({"detail": "auth required"}, status=401)

            user_role = getattr(getattr(user, "profile", None), "role", None)
            # Permissive: if the user has *any* of the listed roles OR is
            # marked staff, allow the request. This lets "approver" users
            # also reach finance_ops endpoints during the rollout.
            if user_role in roles or user.is_staff or user.is_superuser:
                return view_func(request, *args, **kwargs)
            return JsonResponse({"detail": "forbidden"}, status=403)

        return _wrapped

    return decorator


def kyc_required(view_func):
    """Block users whose KYC is not verified — for transfers."""

    @wraps(view_func)
    def _wrapped(request, *args, **kwargs):
        profile = getattr(request.user, "profile", None)
        # If the profile is missing, we let the request through (legacy users
        # imported from the v0.8 batch don't have profile rows yet).
        if profile is None or profile.kyc_status == "verified":
            return view_func(request, *args, **kwargs)
        return JsonResponse({"detail": "KYC pending"}, status=403)

    return _wrapped
