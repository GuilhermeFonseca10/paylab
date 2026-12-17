import pytest

from apikeys.services import create_api_key

pytestmark = pytest.mark.django_db


def test_me_with_a_valid_api_key(api_client, tenant):
    """Test that the /v1/me endpoint returns the correct information when accessed with a valid API key."""
    api_key, raw_key = create_api_key(tenant=tenant, name="Backend")

    response = api_client.get("/v1/me", HTTP_AUTHORIZATION=f"Bearer {raw_key}")

    assert response.status_code == 200
    assert response.json() == {
        "type": "api_key",
        "tenant_id": str(tenant.id),
        "api_key_prefix": api_key.prefix,
    }


def test_me_with_an_invalid_api_key(api_client):
    """Test that the /v1/me endpoint returns a 401 Unauthorized response when accessed with an invalid API key."""
    response = api_client.get(
        "/v1/me", HTTP_AUTHORIZATION="Bearer sk_test_abcd1234_wrong"
    )

    assert response.status_code == 401


def test_me_without_credentials(api_client):
    """Test that the /v1/me endpoint returns a 401 Unauthorized response when accessed without any credentials."""
    response = api_client.get("/v1/me")

    assert response.status_code == 401


def test_login_and_me_with_a_jwt(api_client, admin_user):
    """Test that logging in with a valid user returns a JWT and that the /v1/me endpoint returns the correct information when accessed with that JWT."""
    login = api_client.post(
        "/v1/auth/token",
        {"email": admin_user.email, "password": "s3cret-pass-123"},
        format="json",
    )
    assert login.status_code == 200

    response = api_client.get(
        "/v1/me", HTTP_AUTHORIZATION=f"Bearer {login.json()['access']}"
    )

    assert response.status_code == 200
    assert response.json()["role"] == "admin"
    assert response.json()["tenant_id"] == str(admin_user.tenant_id)


def test_login_with_a_wrong_password(api_client, admin_user):
    """Test that logging in with a wrong password returns a 401 Unauthorized response."""
    response = api_client.post(
        "/v1/auth/token",
        {"email": admin_user.email, "password": "wrong"},
        format="json",
    )

    assert response.status_code == 401
