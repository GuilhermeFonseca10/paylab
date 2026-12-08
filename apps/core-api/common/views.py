import logging

from django.db import connection, transaction
from django.http import JsonResponse

logger = logging.getLogger(__name__)


@transaction.non_atomic_requests
def live(request):
    """Liveness probe: the process is running. It never touches the database."""
    return JsonResponse({"status": "ok"})


@transaction.non_atomic_requests
def ready(request):
    """Readiness probe: the process can talk to the database."""
    try:
        with connection.cursor() as cursor:
            cursor.execute("SELECT 1")
    except Exception:
        logger.exception("Readiness check failed")
        return JsonResponse({"status": "unavailable"}, status=503)
    return JsonResponse({"status": "ok"})
