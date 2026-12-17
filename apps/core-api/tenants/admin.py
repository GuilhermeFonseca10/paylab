from django.contrib import admin

from .models import Tenant


@admin.register(Tenant)
class TenantAdmin(admin.ModelAdmin):
    """Admin interface for the Tenant model."""

    list_display = ("name", "status", "created_at")
    list_filter = ("status",)
    search_fields = ("name",)
