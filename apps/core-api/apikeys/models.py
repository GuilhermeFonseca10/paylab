from django.conf import settings
from django.db import models

from common.models import TenantScopedModel, TimesTampedModel, UUIDModel


class ApiKey(UUIDModel, TimesTampedModel, TenantScopedModel):
    """Model representing an API key."""

    name = models.CharField(max_length=80)
    prefix = models.CharField(max_length=8, unique=True)
    key_hash = models.CharField(max_length=64)
    revoked_at = models.DateTimeField(null=True, blank=True)
    created_by = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        null=True,
        blank=True,
        on_delete=models.SET_NULL,
        related_name="+",
    )

    def __str__(self) -> str:
        """Return a string representation of the ApiKey instance."""
        return f"{self.name} ({self.prefix})"

    @property
    def is_active(self) -> bool:
        """Return True if the API key is active (not revoked), False otherwise."""
        return self.revoked_at is None
