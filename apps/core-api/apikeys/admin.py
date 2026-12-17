from django.contrib import admin

from .models import ApiKey


@admin.register(ApiKey)
class ApiKeyAdmin(admin.ModelAdmin):
    list_display = ("name", "prefix", "tenant", "created_at", "revoked_at")
    list_filter = ("tenant",)
    readonly_fields = tuple(f.name for f in ApiKey._meta.fields)

    def has_add_permission(self, request):
        return False
