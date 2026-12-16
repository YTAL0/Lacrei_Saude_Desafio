import secrets

from django.conf import settings
from rest_framework.authentication import BaseAuthentication
from rest_framework.exceptions import AuthenticationFailed


class ApiKeyUser:
    is_authenticated = True


class ApiKeyAuthentication(BaseAuthentication):
    keyword = "X-API-Key"

    def authenticate(self, request):
        api_key = request.headers.get(self.keyword)
        expected_key = getattr(settings, "API_AUTH_KEY", None)

        if not api_key:
            return None

        if not expected_key or not secrets.compare_digest(api_key, expected_key):
            raise AuthenticationFailed("Chave de API inválida.")

        return (ApiKeyUser(), None)

    def authenticate_header(self, request):
        return self.keyword
