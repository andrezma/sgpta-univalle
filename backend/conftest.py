import pytest
from rest_framework.test import APIClient
from tests.factories import (
    UsuarioFactory,
    EjeFactory,
    ProcesoFactory,
    SubprocesoFactory,
    ProcedimientoFactory,
    SistemaFactory,
    PersonaFactory,
    ProveedorFactory,
    ContratoFactory,
)


@pytest.fixture
def api_client():
    return APIClient()


@pytest.fixture
def admin_user(db):
    return UsuarioFactory(rol="ADMINISTRADOR")


@pytest.fixture
def analista_user(db):
    return UsuarioFactory(rol="ANALISTA")


@pytest.fixture
def consultor_user(db):
    return UsuarioFactory(rol="CONSULTOR")


@pytest.fixture
def director_ti_user(db):
    return UsuarioFactory(rol="DIRECTOR_TI")


@pytest.fixture
def auth_client(api_client, admin_user):
    api_client.force_authenticate(user=admin_user)
    return api_client


@pytest.fixture
def analista_client(api_client, analista_user):
    api_client.force_authenticate(user=analista_user)
    return api_client


@pytest.fixture
def consultor_client(api_client, consultor_user):
    api_client.force_authenticate(user=consultor_user)
    return api_client


@pytest.fixture
def eje(db):
    return EjeFactory()


@pytest.fixture
def proceso(db):
    return ProcesoFactory()


@pytest.fixture
def subproceso(db):
    return SubprocesoFactory()


@pytest.fixture
def procedimiento(db):
    return ProcedimientoFactory()


@pytest.fixture
def sistema(db):
    return SistemaFactory()


@pytest.fixture
def persona(db):
    return PersonaFactory()


@pytest.fixture
def proveedor(db):
    return ProveedorFactory()


@pytest.fixture
def contrato(db):
    return ContratoFactory()
