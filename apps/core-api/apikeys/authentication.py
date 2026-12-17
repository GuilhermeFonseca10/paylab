from rest_framework import authentication, exceptions

from .services import KEY_PREFIX, authenticate_raw_key


class TenantPrincipal:
    """The 'user' of a request authenticated by an API key."""

    is_authenticated = True
    is_anonymous = False

    def __init__(self, api_key):
        self.api_key = api_key
        self.tenant = api_key.tenant


class ApiKeyAuthentication(authentication.BaseAuthentication):
    def authenticate(self, request):
        header = authentication.get_authorization_header(request).decode()
        scheme, _, token = header.partition(" ")
        if scheme != "Bearer" or not token.startswith(KEY_PREFIX):
            return None  # not an API key: let the next authenticator try
        api_key = authenticate_raw_key(token)
        if api_key is None:
            raise exceptions.AuthenticationFailed("Invalid API key.")
        return TenantPrincipal(api_key), api_key

    def authenticate_header(self, request):
        return "Bearer"
