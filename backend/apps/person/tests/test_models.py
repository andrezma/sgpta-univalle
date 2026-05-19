import pytest
from django.core.exceptions import ValidationError
from tests.factories import PersonaFactory, ProveedorFactory, SistemaFactory


@pytest.mark.django_db
class TestSistemaResponsableRF30:
    """RF-30: responsable es persona XOR proveedor."""

    def test_solo_persona_es_valido(self):
        from apps.person.models import SistemaResponsable

        sr = SistemaResponsable(
            sistema=SistemaFactory(),
            persona=PersonaFactory(),
            proveedor=None,
            rol="LIDER_TECNICO",
        )
        sr.clean()  # no debe lanzar

    def test_solo_proveedor_es_valido(self):
        from apps.person.models import SistemaResponsable

        sr = SistemaResponsable(
            sistema=SistemaFactory(),
            persona=None,
            proveedor=ProveedorFactory(),
            rol="SOPORTE",
        )
        sr.clean()  # no debe lanzar

    def test_ambos_lanza_error(self):
        from apps.person.models import SistemaResponsable

        sr = SistemaResponsable(
            sistema=SistemaFactory(),
            persona=PersonaFactory(),
            proveedor=ProveedorFactory(),
            rol="LIDER_TECNICO",
        )
        with pytest.raises(ValidationError, match="persona o proveedor"):
            sr.clean()

    def test_ninguno_lanza_error(self):
        from apps.person.models import SistemaResponsable

        sr = SistemaResponsable(
            sistema=SistemaFactory(),
            persona=None,
            proveedor=None,
            rol="LIDER_TECNICO",
        )
        with pytest.raises(ValidationError, match="persona o proveedor"):
            sr.clean()


@pytest.mark.django_db
class TestSistemaResponsableRF31:
    """RF-31: Líder Funcional siempre es persona interna."""

    def test_lider_funcional_persona_es_valido(self):
        from apps.person.models import SistemaResponsable

        sr = SistemaResponsable(
            sistema=SistemaFactory(),
            persona=PersonaFactory(),
            proveedor=None,
            rol="LIDER_FUNCIONAL",
        )
        sr.clean()  # no debe lanzar

    def test_lider_funcional_proveedor_lanza_error(self):
        from apps.person.models import SistemaResponsable

        sr = SistemaResponsable(
            sistema=SistemaFactory(),
            persona=None,
            proveedor=ProveedorFactory(),
            rol="LIDER_FUNCIONAL",
        )
        with pytest.raises(ValidationError, match="Líder Funcional"):
            sr.clean()
