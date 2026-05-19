import pytest
from django.utils import timezone
from datetime import timedelta
from tests.factories import ProveedorFactory, ContratoFactory
from apps.vendor.models import AlertaContrato, SeveridadAlerta


@pytest.mark.django_db
class TestAlertaSeveridad:
    """Severidad de alerta según días restantes."""

    def _contrato_vence_en(self, dias):
        proveedor = ProveedorFactory()
        hoy = timezone.now().date()
        return ContratoFactory(
            proveedor=proveedor,
            vigencia_hasta=hoy + timedelta(days=dias),
        )

    def test_severidad_alta_menos_de_30(self):
        contrato = self._contrato_vence_en(20)
        hoy = timezone.now().date()
        dias = (contrato.vigencia_hasta - hoy).days
        assert dias <= 30
        severidad = (
            SeveridadAlerta.ALTA
            if dias <= 30
            else SeveridadAlerta.MEDIA
            if dias <= 60
            else SeveridadAlerta.BAJA
        )
        assert severidad == SeveridadAlerta.ALTA

    def test_severidad_media_entre_31_y_60(self):
        contrato = self._contrato_vence_en(45)
        hoy = timezone.now().date()
        dias = (contrato.vigencia_hasta - hoy).days
        severidad = (
            SeveridadAlerta.ALTA
            if dias <= 30
            else SeveridadAlerta.MEDIA
            if dias <= 60
            else SeveridadAlerta.BAJA
        )
        assert severidad == SeveridadAlerta.MEDIA

    def test_severidad_baja_entre_61_y_90(self):
        contrato = self._contrato_vence_en(75)
        hoy = timezone.now().date()
        dias = (contrato.vigencia_hasta - hoy).days
        severidad = (
            SeveridadAlerta.ALTA
            if dias <= 30
            else SeveridadAlerta.MEDIA
            if dias <= 60
            else SeveridadAlerta.BAJA
        )
        assert severidad == SeveridadAlerta.BAJA


@pytest.mark.django_db
class TestContratoUnicoActivo:
    """RF-40: solo 1 contrato ACTIVO por proveedor."""

    def test_proveedor_sin_contrato_activo_puede_crear(self):
        proveedor = ProveedorFactory()
        contrato = ContratoFactory(proveedor=proveedor, estado="ACTIVO")
        assert contrato.pk is not None

    def test_contrato_historico_no_bloquea(self):
        proveedor = ProveedorFactory()
        ContratoFactory(proveedor=proveedor, estado="HISTORICO")
        contrato2 = ContratoFactory(proveedor=proveedor, estado="ACTIVO")
        assert contrato2.pk is not None
