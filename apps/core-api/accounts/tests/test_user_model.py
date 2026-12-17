import pytest
from django.db import IntegrityError

from accounts.models import User

pytestmark = pytest.mark.django_db


def test_create_user_normalizes_email(tenant):
    """Test that creating a user normalizes the email address to lowercase."""
    user = User.objects.create_user(
        email="Admin@ACME.Test", password="pw-12345", tenant=tenant
    )

    assert user.email == "admin@acme.test"


def test_user_password_is_hashed(tenant):
    """Test that creating a user hashes the password and does not store it in plaintext."""
    user = User.objects.create_user(
        email="a@acme.test", password="pw-12345", tenant=tenant
    )

    assert user.password != "pw-12345"
    assert user.check_password("pw-12345")


def test_staff_user_can_exist_without_tenant():
    """Test that creating a superuser does not require a tenant and sets is_staff to True."""
    user = User.objects.create_superuser(email="root@paylab.test", password="pw-12345")

    assert user.tenant is None
    assert user.is_staff


def test_regular_user_requires_a_tenant():
    """Test that creating a regular user without a tenant raises an IntegrityError."""
    with pytest.raises(IntegrityError):
        User.objects.create_user(email="lost@acme.test", password="pw-12345")
