from rest_framework.permissions import BasePermission


class IsAdministrador(BasePermission):
    def has_permission(self, request, view):
        return request.user.is_authenticated and request.user.rol == "ADMINISTRADOR"


class IsAdministradorOrAnalista(BasePermission):
    def has_permission(self, request, view):
        return request.user.is_authenticated and request.user.rol in (
            "ADMINISTRADOR",
            "ANALISTA",
        )


class IsAdministradorOrDirectorTI(BasePermission):
    def has_permission(self, request, view):
        return request.user.is_authenticated and request.user.rol in (
            "ADMINISTRADOR",
            "DIRECTOR_TI",
        )


class IsAdministradorOrAnalistaOrDirectorTI(BasePermission):
    def has_permission(self, request, view):
        return request.user.is_authenticated and request.user.rol in (
            "ADMINISTRADOR",
            "ANALISTA",
            "DIRECTOR_TI",
        )


class IsReadOnly(BasePermission):
    def has_permission(self, request, view):
        return request.user.is_authenticated and request.method in (
            "GET",
            "HEAD",
            "OPTIONS",
        )
