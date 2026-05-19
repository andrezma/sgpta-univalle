import pytest
from rest_framework import status
from tests.factories import SistemaFactory, ProcedimientoFactory, ProveedorFactory


@pytest.mark.django_db
class TestSistemasAPI:
    url = "/api/v1/systems/"

    def test_todos_los_roles_pueden_listar(self, consultor_client):
        SistemaFactory.create_batch(2)
        resp = consultor_client.get(self.url)
        assert resp.status_code == status.HTTP_200_OK

    def test_director_ti_puede_crear_sistema(self, api_client, director_ti_user):
        api_client.force_authenticate(user=director_ti_user)
        payload = {
            "nombre": "SIA",
            "tipo": "INTERNO",
            "estado": "ACTIVO",
            "criticidad": "ALTA",
        }
        resp = api_client.post(self.url, payload)
        assert resp.status_code == status.HTTP_201_CREATED

    def test_consultor_no_puede_crear_sistema(self, consultor_client):
        payload = {"nombre": "SIA", "tipo": "INTERNO", "estado": "ACTIVO", "criticidad": "ALTA"}
        resp = consultor_client.post(self.url, payload)
        assert resp.status_code == status.HTTP_403_FORBIDDEN

    def test_filtro_por_tipo_y_estado(self, consultor_client):
        SistemaFactory(tipo="SAAS", estado="ACTIVO")
        SistemaFactory(tipo="INTERNO", estado="ACTIVO")
        SistemaFactory(tipo="SAAS", estado="INACTIVO")

        resp = consultor_client.get(f"{self.url}?tipo=SAAS&estado=ACTIVO")
        assert resp.status_code == status.HTTP_200_OK
        assert resp.data["count"] == 1

    def test_endpoint_huerfanos(self, auth_client):
        SistemaFactory()  # 0 procedimientos
        sistema_con_proc = SistemaFactory()
        for _ in range(5):
            sistema_con_proc.procedimientos.add(ProcedimientoFactory())

        resp = auth_client.get(f"{self.url}huerfanos/")
        assert resp.status_code == status.HTTP_200_OK

    def test_asociar_procedimiento(self, auth_client):
        sistema = SistemaFactory()
        proc = ProcedimientoFactory()
        resp = auth_client.post(
            f"{self.url}{sistema.pk}/procedimientos/",
            {"procedimiento": str(proc.pk), "es_principal": True},
        )
        assert resp.status_code == status.HTTP_201_CREATED

    def test_sistema_saas_con_proveedor(self, auth_client):
        proveedor = ProveedorFactory()
        payload = {
            "nombre": "Salesforce",
            "tipo": "SAAS",
            "estado": "ACTIVO",
            "criticidad": "ALTA",
            "proveedor": str(proveedor.pk),
        }
        resp = auth_client.post(self.url, payload)
        assert resp.status_code == status.HTTP_201_CREATED
        assert resp.data["proveedor"] is not None
