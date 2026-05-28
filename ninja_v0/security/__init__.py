from ninja_v0.security.apikey import APIKeyCookie, APIKeyHeader, APIKeyQuery
from ninja_v0.security.http import HttpBasicAuth, HttpBearer
from ninja_v0.security.session import SessionAuth, SessionAuthSuperUser

__all__ = [
    "APIKeyCookie",
    "APIKeyHeader",
    "APIKeyQuery",
    "HttpBasicAuth",
    "HttpBearer",
    "SessionAuth",
    "SessionAuthSuperUser",
    "django_auth",
]

django_auth = SessionAuth()
django_auth_superuser = SessionAuthSuperUser()
