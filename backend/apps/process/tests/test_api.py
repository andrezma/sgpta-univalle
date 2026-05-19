import pytest
from rest_framework import status
from tests.factories import EjeFactory, ProcesoFactory


@pytest.mark.django_db
class TestEjesAPI:
    url = "/api/v1/process/ejes/"

    def test_consultor_puede_listar_ejes(self, consultor_client):
        EjeFactory.create_batch(3)
        resp = consultor_client.get(self.url)
        assert resp.status_code == status.HTTP_200_OK
        assert resp.data["count"] >= 3

    def test_analista_puede_crear_eje(self, analista_client):
        payload = {"codigo": "E99", "nombre": "Test", "tipo": "MISIONAL", "descripcion": ""}
        resp = analista_client.post(self.url, payload)
        assert resp.status_code == status.HTTP_201_CREATED
        assert resp.data["codigo"] == "E99"

    def test_consultor_no_puede_crear_eje(self, consultor_client):
        payload = {"codigo": "E99", "nombre": "Test", "tipo": "MISIONAL"}
        resp = consultor_client.post(self.url, payload)
        assert resp.status_code == status.HTTP_403_FORBIDDEN

    def test_anonimo_no_puede_listar(self, api_client):
        resp = api_client.get(self.url)
        assert resp.status_code == status.HTTP_401_UNAUTHORIZED

    def test_detalle_eje(self, consultor_client):
        eje = EjeFactory()
        resp = consultor_client.get(f"{self.url}{eje.pk}/")
        assert resp.status_code == status.HTTP_200_OK
        assert resp.data["codigo"] == eje.codigo

    def test_eje_inexistente_retorna_404(self, auth_client):
        import uuid
        resp = auth_client.get(f"{self.url}{uuid.uuid4()}/")
        assert resp.status_code == status.HTTP_404_NOT_FOUND


@pytest.mark.django_db
class TestProcesosAPI:
    url = "/api/v1/process/procesos/"

    def test_crear_proceso_requiere_eje_valido(self, analista_client):
        import uuid
        payload = {"codigo": "P-01", "nombre": "Test", "eje": str(uuid.uuid4())}
        resp = analista_client.post(self.url, payload)
        assert resp.status_code == status.HTTP_400_BAD_REQUEST

    def test_listar_filtrado_por_eje(self, consultor_client):
        eje1 = EjeFactory()
        eje2 = EjeFactory()
        ProcesoFactory.create_batch(2, eje=eje1)
        ProcesoFactory.create_batch(3, eje=eje2)

        resp = consultor_client.get(f"{self.url}?eje={eje1.pk}")
        assert resp.status_code == status.HTTP_200_OK
        assert resp.data["count"] == 2
