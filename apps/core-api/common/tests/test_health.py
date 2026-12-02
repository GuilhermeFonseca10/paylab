from unittest.mock import patch

import pytest  # type: ignore
from django.db import OperationalError
from django.urls import reverse


def test_live_returns_ok(client):
    """process is running. It never touches the database."""

    response = client.get(reverse("health-live"))

    assert response.status_code == 200
    assert response.json() == {"status": "ok"}


@pytest.mark.django_db
def test_ready_returns_ok_when_database_is_up(client):
    """process is running and database is up."""

    response = client.get(reverse("health-ready"))

    assert response.status_code == 200
    assert response.json() == {"status": "ok"}


def test_ready_returns_503_when_database_is_down(client):
    """process is running but database is down. We simulate
    this by mocking the connection.cursor()
    method to raise an OperationalError."""

    with patch("common.views.connection") as fake_connection:
        fake_connection.cursor.side_effect = OperationalError("Database is down")
        response = client.get(reverse("health-ready"))

    assert response.status_code == 503
    assert response.json() == {"status": "unavailable"}
