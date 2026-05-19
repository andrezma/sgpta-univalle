import pytest
from rest_framework import status
from tests.factories import ProveedorFactory, ContratoFactory
from django.utils import timezone
from datetime import timedelta


@pytest.mark.django_db
class TestContratoUnicoActivoRF40:
    """RF-40: el serializer debe rechazar un segundo contrato ACTIVO para el mismo proveedor."""

    def test_segundo_contrato_activo_retorna_400(self, auth_client):
        proveedor = ProveedorFactory()
        ContratoFactory(proveedor=proveedor, estado="ACTIVO")

        hoy = timezone.now().date()
        payload = {
            "proveedor": str(proveedor.pk),
            "tipo": "SOPORTE",
            "vigencia_desde": str(hoy),
            "vigencia_hasta": str(hoy + timedelta(days=365)),
            "monto": "5000000.00",
            "estado": "ACTIVO",
        }
        resp = auth_client.post("/api/v1/vendors/contratos/", payload)
        assert resp.status_code == status.HTTP_400_BAD_REQUEST

    def test_contrato_historico_no_bloquea_nuevo_activo(self, auth_client):
        proveedor = ProveedorFactory()
        ContratoFactory(proveedor=proveedor, estado="HISTORICO")

        hoy = timezone.now().date()
        payload = {
            "proveedor": str(proveedor.pk),
            "tipo": "LICENCIA",
            "vigencia_desde": str(hoy),
            "vigencia_hasta": str(hoy + timedelta(days=365)),
            "monto": "8000000.00",
            "estado": "ACTIVO",
        }
        resp = auth_client.post("/api/v1/vendors/contratos/", payload)
        assert resp.status_code == status.HTTP_201_CREATED


@pytest.mark.django_db
class TestContratosProximosVencer:
    def test_endpoint_proximos_vencer(self, consultor_client):
        proveedor = ProveedorFactory()
        hoy = timezone.now().date()
        ContratoFactory(proveedor=proveedor, vigencia_hasta=hoy + timedelta(days=20), estado="ACTIVO")

        resp = consultor_client.get("/api/v1/vendors/contratos/proximos_vencer/")
        assert resp.status_code == status.HTTP_200_OK
        assert resp.data["count"] >= 1


@pytest.mark.django_db
class TestProveedoresAPI:
    def test_consultor_puede_listar(self, consultor_client):
        ProveedorFactory.create_batch(3)
        resp = consultor_client.get("/api/v1/vendors/")
        assert resp.status_code == status.HTTP_200_OK

    def test_analista_no_puede_crear_proveedor(self, analista_client):
        payload = {"nombre": "Test SA", "nit": "999-1", "email": "test@test.com"}
        resp = analista_client.post("/api/v1/vendors/", payload)
        assert resp.status_code == status.HTTP_403_FORBIDDEN

    def test_director_ti_puede_crear_proveedor(self, api_client, director_ti_user):
        api_client.force_authenticate(user=director_ti_user)
        payload = {"nombre": "Test SA", "nit": "999999-1", "email": "test@test.com"}
        resp = api_client.post("/api/v1/vendors/", payload)
        assert resp.status_code == status.HTTP_201_CREATED
