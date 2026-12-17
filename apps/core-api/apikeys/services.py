import hashlib
import hmac
import secrets

from django.utils import timezone

from tenants.models import Tenant

from .models import ApiKey

KEY_PREFIX = "sk_test_"


def hash_key(raw_key: str) -> str:
    """Return the SHA-256 hex digest of a raw API key."""
    return hashlib.sha256(raw_key.encode()).hexdigest()


def create_api_key(*, tenant: Tenant, name: str, created_by=None) -> tuple[ApiKey, str]:
    """Create an API key and return it together with the raw secret.

    The raw key is returned only here and is never stored.
    """
    prefix = secrets.token_hex(4)
    secret = secrets.token_urlsafe(32)
    raw_key = f"{KEY_PREFIX}{prefix}_{secret}"
    api_key = ApiKey.objects.create(
        tenant=tenant,
        name=name,
        prefix=prefix,
        key_hash=hash_key(raw_key),
        created_by=created_by,
    )
    return api_key, raw_key


def revoke_api_key(api_key: ApiKey) -> None:
    if api_key.revoked_at is None:
        api_key.revoked_at = timezone.now()
        api_key.save(update_fields=["revoked_at", "updated_at"])


def authenticate_raw_key(raw_key: str) -> ApiKey | None:
    """Return the active ApiKey matching the raw key, or None."""
    if not raw_key.startswith(KEY_PREFIX):
        return None
    parts = raw_key.split("_", 3)
    if len(parts) != 4:
        return None
    prefix = parts[2]
    try:
        api_key = ApiKey.objects.select_related("tenant").get(prefix=prefix)
    except ApiKey.DoesNotExist:
        return None
    if not hmac.compare_digest(api_key.key_hash, hash_key(raw_key)):
        return None
    if not api_key.is_active or api_key.tenant.status != Tenant.Status.ACTIVE:
        return None
    return api_key
