from datetime import timedelta

from django.db import DatabaseError
from django.http import JsonResponse
from django.utils import timezone
from django.views.decorators.cache import never_cache

from .models import Heartbeat


@never_cache
def health(request):
    try:
        beat = Heartbeat.objects.filter(name='worker').first()
    except DatabaseError:
        return JsonResponse({'database': 'down'}, status=503)
    last_run = beat.last_run if beat else None
    worker_ok = last_run is not None and timezone.now() - last_run < timedelta(minutes=5)
    return JsonResponse(
        {
            'database': 'ok',
            'worker': 'ok' if worker_ok else 'late',
            'worker_last_run': last_run,
        },
        status=200 if worker_ok else 503,
    )