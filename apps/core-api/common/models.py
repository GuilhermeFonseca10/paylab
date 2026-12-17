# Create your models here.
import uuid

from django.db import models


class UUIDModel(models.Model):
    """Abstract model with a UUID primary key."""

    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)

    class Meta:
        """Class Meta for UUIDModel."""

        abstract = True


class TimesTampedModel(models.Model):
    """Abstract model that records creation and update times"""

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        """Class Meta for TimesTampeModel."""

        abstract = True


class TenantScopedModel(models.Model):
    """Abstract model for rows that belong to exactly one tenant."""

    tenant = models.ForeignKey(
        "tenants.Tenant",
        on_delete=models.PROTECT,
        related_name="+",
    )

    class Meta:
        """Class Meta for TenantScopedModel."""

        abstract = True
