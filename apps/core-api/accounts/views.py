from rest_framework.response import Response
from rest_framework.views import APIView

from apikeys.authentication import TenantPrincipal


class MeView(APIView):
    """Describe who is making the request (API key or user)."""

    def get(self, request):
        principal = request.user
        if isinstance(principal, TenantPrincipal):
            data = {
                "type": "api_key",
                "tenant_id": str(principal.tenant.id),
                "api_key_prefix": principal.api_key.prefix,
            }
        else:
            data = {
                "type": "user",
                "id": str(principal.id),
                "email": principal.email,
                "role": principal.role,
                "tenant_id": str(principal.tenant_id) if principal.tenant_id else None,
            }
        return Response(data)
