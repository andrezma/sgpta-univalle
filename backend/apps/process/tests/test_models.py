import pytest
from tests.factories import EjeFactory, ProcesoFactory, SubprocesoFactory, ProcedimientoFactory


@pytest.mark.django_db
class TestJerarquiaProcesos:
    """Validación de integridad de la jerarquía Eje→Proceso→Subproceso→Procedimiento."""

    def test_eje_codigo_unico(self):
        from django.db import IntegrityError

        EjeFactory(codigo="E1")
        with pytest.raises(IntegrityError):
            EjeFactory(codigo="E1")

    def test_proceso_codigo_unico_por_eje(self):
        from django.db import IntegrityError

        eje = EjeFactory()
        ProcesoFactory(codigo="P-01", eje=eje)
        with pytest.raises(IntegrityError):
            ProcesoFactory(codigo="P-01", eje=eje)

    def test_proceso_mismo_codigo_diferente_eje_es_valido(self):
        eje1 = EjeFactory()
        eje2 = EjeFactory()
        p1 = ProcesoFactory(codigo="P-01", eje=eje1)
        p2 = ProcesoFactory(codigo="P-01", eje=eje2)
        assert p1.pk != p2.pk

    def test_procedimiento_orden_unico_por_subproceso(self):
        from django.db import IntegrityError

        sub = SubprocesoFactory()
        ProcedimientoFactory(orden=1, subproceso=sub)
        with pytest.raises(IntegrityError):
            ProcedimientoFactory(orden=1, subproceso=sub)

    def test_str_eje(self):
        eje = EjeFactory(codigo="E1", nombre="Estratégico")
        assert "E1" in str(eje)
        assert "Estratégico" in str(eje)

    def test_str_procedimiento(self):
        proc = ProcedimientoFactory(orden=3, descripcion="Verificar acceso al sistema")
        assert "3" in str(proc)
