import logging
import time

from django.core.management.base import BaseCommand
from django.db import close_old_connections
from django.utils import timezone

from health.models import Heartbeat

log = logging.getLogger(__name__)


def heartbeat():
    Heartbeat.objects.update_or_create(name='worker', defaults={'last_run': timezone.now()})


JOBS = [
    (60, heartbeat),
]


class Command(BaseCommand):
    help = 'Runs the scheduled jobs in a loop'

    def handle(self, *args, **options):
        self.stdout.write('Worker started')
        next_run = [0.0] * len(JOBS)
        while True:
            for i, (interval, job) in enumerate(JOBS):
                if time.monotonic() >= next_run[i]:
                    next_run[i] = time.monotonic() + interval
                    close_old_connections()
                    try:
                        job()
                    except Exception:
                        log.exception('%s failed', job.__name__)
            time.sleep(1)