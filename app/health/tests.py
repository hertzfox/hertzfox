from datetime import timedelta

import pytest
from django.utils import timezone

from health.models import Heartbeat

pytestmark = pytest.mark.django_db


def test_worker_ok_with_fresh_heartbeat(client):
    Heartbeat.objects.create(name='worker', last_run=timezone.now())
    response = client.get('/health/')
    assert response.status_code == 200
    assert response.json()['worker'] == 'ok'


def test_worker_late_without_heartbeat(client):
    response = client.get('/health/')
    assert response.status_code == 503
    assert response.json() == {'database': 'ok', 'worker': 'late', 'worker_last_run': None}


def test_worker_late_with_old_heartbeat(client):
    Heartbeat.objects.create(name='worker', last_run=timezone.now() - timedelta(minutes=10))
    response = client.get('/health/')
    assert response.status_code == 503
    assert response.json()['worker'] == 'late'