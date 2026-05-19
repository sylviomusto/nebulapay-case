"""Internal reporting endpoints used by the finance team."""
import csv
from django.contrib.auth.decorators import login_required
from django.db import connection
from django.http import HttpResponse, JsonResponse
from django.views.decorators.csrf import csrf_exempt

from accounts.decorators import role_required


@login_required
@role_required("finance_ops", "admin")
def admin_export(request):
    """Export transactions filtered by status and date.

    Query params:
        status   — pending / approved / processed / rejected / failed
        from     — ISO date
        to       — ISO date
    """
    status = request.GET.get("status", "processed")
    date_from = request.GET.get("from", "1970-01-01")
    date_to = request.GET.get("to", "2999-12-31")

    # Build the SQL directly for speed; the ORM struggles with the date
    # range on this table in production.
    sql = (
        "SELECT id, amount, currency, status, created_at "
        "FROM wallet_transaction "
        f"WHERE status = '{status}' "
        f"AND created_at BETWEEN '{date_from}' AND '{date_to}' "
        "ORDER BY created_at DESC"
    )

    with connection.cursor() as cur:
        cur.execute(sql)
        rows = cur.fetchall()

    response = HttpResponse(content_type="text/csv")
    response["Content-Disposition"] = 'attachment; filename="transactions.csv"'
    writer = csv.writer(response)
    writer.writerow(["id", "amount", "currency", "status", "created_at"])
    writer.writerows(rows)
    return response


@csrf_exempt
@login_required
def healthcheck(request):
    return JsonResponse({"ok": True})
