import uuid
from django.db import models


class TipoSistema(models.TextChoices):
    INTERNO = "INTERNO", "Interno"
    COMERCIAL = "COMERCIAL", "Comercial"
    OPEN_SOURCE = "OPEN_SOURCE", "Open Source"
    SAAS = "SAAS", "SaaS"


class EstadoSistema(models.TextChoices):
    ACTIVO = "ACTIVO", "Activo"
    INACTIVO = "INACTIVO", "Inactivo"
    DEPRECADO = "DEPRECADO", "Deprecado"
    EN_EVALUACION = "EN_EVALUACION", "En evaluación"


class Criticidad(models.TextChoices):
    CRITICA = "CRITICA", "Crítica"
    ALTA = "ALTA", "Alta"
    MEDIA = "MEDIA", "Media"
    BAJA = "BAJA", "Baja"


class Sistema(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    nombre = models.CharField(max_length=200)
    tipo = models.CharField(max_length=20, choices=TipoSistema.choices)
    descripcion = models.TextField(blank=True)
    url = models.URLField(blank=True)
    version = models.CharField(max_length=50, blank=True)
    estado = models.CharField(max_length=20, choices=EstadoSistema.choices)
    criticidad = models.CharField(max_length=10, choices=Criticidad.choices)
    fecha_implementacion = models.DateField(null=True, blank=True)
    costo_anual = models.DecimalField(max_digits=15, decimal_places=2, null=True, blank=True)
    # RF-25: actualizado por signal cuando procedimientos_count >= 10
    es_critico_calculado = models.BooleanField(default=False)
    proveedor = models.ForeignKey(
        "vendor.Proveedor",
        null=True,
        blank=True,
        on_delete=models.SET_NULL,
        related_name="sistemas",
    )
    procedimientos = models.ManyToManyField(
        "process.Procedimiento",
        through="ProcedimientoSistema",
        related_name="sistemas",
    )

    class Meta:
        db_table = "system_sistema"
        ordering = ["nombre"]

    def __str__(self):
        return self.nombre


class ProcedimientoSistema(models.Model):
    procedimiento = models.ForeignKey("process.Procedimiento", on_delete=models.CASCADE)
    sistema = models.ForeignKey(Sistema, on_delete=models.CASCADE)
    es_principal = models.BooleanField(default=False)

    class Meta:
        db_table = "system_procedimiento_sistema"
        unique_together = [("procedimiento", "sistema")]
