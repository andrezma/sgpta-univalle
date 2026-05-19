import pytest
from django.urls import reverse
from rest_framework import status
from tests.factories import UsuarioFactory


@pytest.mark.django_db
class TestLoginAPI:
    url = "/api/v1/auth/login/"

    def test_login_credenciales_correctas(self, api_client):
        user = UsuarioFactory()
        user.set_password("testpass123")
        user.save()

        resp = api_client.post(self.url, {"username": user.username, "password": "testpass123"})
        assert resp.status_code == status.HTTP_200_OK
        assert "access" in resp.data
        assert "refresh" in resp.data
        assert resp.data["user"]["rol"] == user.rol

    def test_login_credenciales_incorrectas(self, api_client):
        user = UsuarioFactory()
        resp = api_client.post(self.url, {"username": user.username, "password": "wrong"})
        assert resp.status_code == status.HTTP_401_UNAUTHORIZED

    def test_me_requiere_autenticacion(self, api_client):
        resp = api_client.get("/api/v1/auth/me/")
        assert resp.status_code == status.HTTP_401_UNAUTHORIZED

    def test_me_retorna_usuario_autenticado(self, auth_client, admin_user):
        resp = auth_client.get("/api/v1/auth/me/")
        assert resp.status_code == status.HTTP_200_OK
        assert resp.data["username"] == admin_user.username
        assert resp.data["rol"] == "ADMINISTRADOR"


@pytest.mark.django_db
class TestUsuariosRBAC:
    url = "/api/v1/auth/users/"

    def test_administrador_puede_listar_usuarios(self, auth_client):
        resp = auth_client.get(self.url)
        assert resp.status_code == status.HTTP_200_OK

    def test_consultor_no_puede_listar_usuarios(self, consultor_client):
        resp = consultor_client.get(self.url)
        assert resp.status_code == status.HTTP_403_FORBIDDEN

    def test_analista_no_puede_listar_usuarios(self, analista_client):
        resp = analista_client.get(self.url)
        assert resp.status_code == status.HTTP_403_FORBIDDEN
