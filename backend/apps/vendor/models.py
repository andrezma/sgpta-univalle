import uuid
from django.db import models


class TipoContrato(models.TextChoices):
    SERVICIO = "SERVICIO", "Servicio"
    LICENCIA = "LICENCIA", "Licencia"
    SOPORTE = "SOPORTE", "Soporte"
    MANTENIMIENTO = "MANTENIMIENTO", "Mantenimiento"


class EstadoContrato(models.TextChoices):
    ACTIVO = "ACTIVO", "Activo"
    HISTORICO = "HISTORICO", "Histórico"
    VENCIDO = "VENCIDO", "Vencido"


class SeveridadAlerta(models.TextChoices):
    ALTA = "ALTA", "Alta"    # ≤30 días
    MEDIA = "MEDIA", "Media"  # 31–60 días
    BAJA = "BAJA", "Baja"   # 61–90 días


class Proveedor(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    nombre = models.CharField(max_length=200)
    nit = models.CharField(max_length=20, unique=True)
    email = models.EmailField()
    telefono = models.CharField(max_length=20, blank=True)
    web = models.URLField(blank=True)
    direccion = models.TextField(blank=True)

    class Meta:
        db_table = "vendor_proveedor"
        ordering = ["nombre"]

    def __str__(self):
        return f"{self.nombre} ({self.nit})"


class Contrato(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    proveedor = models.ForeignKey(Proveedor, on_delete=models.PROTECT, related_name="contratos")
    tipo = models.CharField(max_length=20, choices=TipoContrato.choices)
    vigencia_desde = models.DateField()
    vigencia_hasta = models.DateField()
    monto = models.DecimalField(max_digits=15, decimal_places=2)
    estado = models.CharField(
        max_length=10, choices=EstadoContrato.choices, default=EstadoContrato.ACTIVO
    )
    archivo_pdf = models.FileField(upload_to="contratos/", null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = "vendor_contrato"
        ordering = ["-vigencia_hasta"]

    def __str__(self):
        return f"{self.proveedor.nombre} — {self.tipo} ({self.vigencia_hasta})"


class AlertaContrato(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    contrato = models.ForeignKey(Contrato, on_delete=models.CASCADE, related_name="alertas")
    dias_restantes = models.IntegerField()
    severidad = models.CharField(max_length=5, choices=SeveridadAlerta.choices)
    notificado = models.BooleanField(default=False)
    fecha_alerta = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = "vendor_alerta_contrato"
        ordering = ["dias_restantes"]
