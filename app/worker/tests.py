import pytest

from health.models import Heartbeat
from worker.management.commands.run_worker import heartbeat

pytestmark = pytest.mark.django_db


def test_heartbeat_keeps_one_row_and_moves_forward():
    heartbeat()
    first = Heartbeat.objects.get(name='worker').last_run
    heartbeat()
    assert Heartbeat.objects.count() == 1
    assert Heartbeat.objects.get(name='worker').last_run > first