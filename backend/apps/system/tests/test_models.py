import pytest
from tests.factories import SistemaFactory, ProcedimientoFactory


@pytest.mark.django_db
class TestSistemaEsCriticoCalculadoRF25:
    """RF-25: es_critico_calculado = True cuando sistema tiene ≥10 procedimientos."""

    def test_inicialmente_no_critico(self):
        sistema = SistemaFactory()
        assert sistema.es_critico_calculado is False

    def test_menos_de_10_no_es_critico(self):
        sistema = SistemaFactory()
        for i in range(9):
            proc = ProcedimientoFactory()
            sistema.procedimientos.add(proc)
        sistema.refresh_from_db()
        assert sistema.es_critico_calculado is False

    def test_exactamente_10_es_critico(self):
        sistema = SistemaFactory()
        for i in range(10):
            proc = ProcedimientoFactory()
            sistema.procedimientos.add(proc)
        sistema.refresh_from_db()
        assert sistema.es_critico_calculado is True

    def test_mas_de_10_sigue_critico(self):
        sistema = SistemaFactory()
        for i in range(15):
            proc = ProcedimientoFactory()
            sistema.procedimientos.add(proc)
        sistema.refresh_from_db()
        assert sistema.es_critico_calculado is True

    def test_al_remover_baja_de_10_deja_de_ser_critico(self):
        sistema = SistemaFactory()
        procs = [ProcedimientoFactory() for _ in range(10)]
        for p in procs:
            sistema.procedimientos.add(p)
        sistema.refresh_from_db()
        assert sistema.es_critico_calculado is True

        sistema.procedimientos.remove(procs[0])
        sistema.refresh_from_db()
        assert sistema.es_critico_calculado is False
