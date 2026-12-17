import pytest
from rest_framework.test import APIClient

from accounts.models import User
from tenants.models import Tenant


@pytest.fixture
def api_client():
    """fixture that returns an APIClient instance for making requests to the API."""
    return APIClient()


@pytest.fixture
def tenant(db):
    """fixture that returns a Tenant instance for testing."""
    return Tenant.objects.create(name="Acme Store")


@pytest.fixture
def other_tenant(db):
    """fixture that returns a different Tenant instance for testing."""
    return Tenant.objects.create(name="Globex Shop")


@pytest.fixture
def admin_user(tenant):
    """fixture that returns an admin User instance for testing."""
    return User.objects.create_user(
        email="admin@acme.test",
        password="s3cret-pass-123",
        tenant=tenant,
        role=User.Role.ADMIN,
    )
