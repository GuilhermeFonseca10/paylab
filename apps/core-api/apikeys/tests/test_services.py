import pytest

from apikeys.services import (
    authenticate_raw_key,
    create_api_key,
    hash_key,
    revoke_api_key,
)
from tenants.models import Tenant

pytestmark = pytest.mark.django_db


def test_create_api_key_stores_only_the_hash(tenant):
    """Test that creating an API key stores only the hash of the key and not the raw key itself."""
    api_key, raw_key = create_api_key(tenant=tenant, name="Backend")

    assert raw_key.startswith("sk_test_")
    assert api_key.key_hash == hash_key(raw_key)
    assert raw_key not in api_key.key_hash
    assert len(api_key.key_hash) == 64


def test_authenticate_accepts_a_valid_key(tenant):
    """Test that authenticating with a valid API key returns the corresponding API key object."""
    api_key, raw_key = create_api_key(tenant=tenant, name="Backend")

    assert authenticate_raw_key(raw_key) == api_key


def test_authenticate_rejects_a_tampered_secret(tenant):
    """Test that authenticating with a tampered API key returns None."""
    _, raw_key = create_api_key(tenant=tenant, name="Backend")
    tampered = raw_key[:-1] + ("a" if raw_key[-1] != "a" else "b")

    assert authenticate_raw_key(tampered) is None


def test_authenticate_rejects_a_revoked_key(tenant):
    """Test that authenticating with a revoked API key returns None."""
    api_key, raw_key = create_api_key(tenant=tenant, name="Backend")
    revoke_api_key(api_key)

    assert authenticate_raw_key(raw_key) is None


def test_authenticate_rejects_a_suspended_tenant(tenant):
    """Test that authenticating with an API key for a suspended tenant returns None."""
    _, raw_key = create_api_key(tenant=tenant, name="Backend")
    tenant.status = Tenant.Status.SUSPENDED
    tenant.save()

    assert authenticate_raw_key(raw_key) is None


@pytest.mark.parametrize(
    "raw_key", ["", "garbage", "sk_test_", "sk_test_abc", "sk_live_x_y"]
)
def test_authenticate_rejects_malformed_keys(raw_key):
    """Test that authenticating with malformed API keys returns None."""
    assert authenticate_raw_key(raw_key) is None
