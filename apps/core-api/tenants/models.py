from django.db import models

from common.models import TimesTampedModel, UUIDModel


class Tenant(TimesTampedModel, UUIDModel):
    """Model representing a tenant."""

    class Status(models.TextChoices):
        """Enum for tenant status."""

        ACTIVE = "active", "Active"
        SUSPENDED = "suspended", "Suspended"

    name = models.CharField(max_length=120, unique=True)
    status = models.CharField(
        max_length=16,
        choices=Status.choices,
        default=Status.ACTIVE,
    )

    def __str__(self) -> str:
        return str(self.name)
