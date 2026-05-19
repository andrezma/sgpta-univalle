import uuid
from django.db import models


class TipoEje(models.TextChoices):
    ESTRATEGICO = "ESTRATEGICO", "Estratégico"
    MISIONAL = "MISIONAL", "Misional"
    SOPORTE = "SOPORTE", "Soporte"
    CONTROL_EVALUACION = "CONTROL_EVALUACION", "Control y Evaluación"


class Eje(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    codigo = models.CharField(max_length=10, unique=True)
    nombre = models.CharField(max_length=100)
    descripcion = models.TextField(blank=True)
    tipo = models.CharField(max_length=30, choices=TipoEje.choices)

    class Meta:
        db_table = "process_eje"
        ordering = ["codigo"]

    def __str__(self):
        return f"{self.codigo} — {self.nombre}"


class Proceso(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    codigo = models.CharField(max_length=20)
    nombre = models.CharField(max_length=200)
    descripcion = models.TextField(blank=True)
    eje = models.ForeignKey(Eje, on_delete=models.PROTECT, related_name="procesos")

    class Meta:
        db_table = "process_proceso"
        unique_together = [("codigo", "eje")]
        ordering = ["codigo"]

    def __str__(self):
        return f"{self.codigo} — {self.nombre}"


class Subproceso(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    codigo = models.CharField(max_length=20)
    nombre = models.CharField(max_length=200)
    descripcion = models.TextField(blank=True)
    proceso = models.ForeignKey(Proceso, on_delete=models.PROTECT, related_name="subprocesos")

    class Meta:
        db_table = "process_subproceso"
        unique_together = [("codigo", "proceso")]
        ordering = ["codigo"]

    def __str__(self):
        return f"{self.codigo} — {self.nombre}"


class Procedimiento(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    descripcion = models.TextField()
    orden = models.PositiveIntegerField()
    subproceso = models.ForeignKey(
        Subproceso, on_delete=models.PROTECT, related_name="procedimientos"
    )

    class Meta:
        db_table = "process_procedimiento"
        unique_together = [("orden", "subproceso")]
        ordering = ["orden"]

    def __str__(self):
        return f"{self.subproceso.codigo}-{self.orden}: {self.descripcion[:60]}"


class EstadoDocumento(models.TextChoices):
    VIGENTE = "VIGENTE", "Vigente"
    OBSOLETO = "OBSOLETO", "Obsoleto"
    EN_REVISION = "EN_REVISION", "En revisión"


class Documento(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    codigo = models.CharField(max_length=20, unique=True)
    titulo = models.CharField(max_length=300)
    version = models.CharField(max_length=20)
    fecha = models.DateField()
    estado = models.CharField(max_length=20, choices=EstadoDocumento.choices)
    procedimientos = models.ManyToManyField(
        Procedimiento,
        through="ProcedimientoDocumento",
        related_name="documentos",
    )

    class Meta:
        db_table = "process_documento"
        ordering = ["codigo"]

    def __str__(self):
        return f"{self.codigo} — {self.titulo}"


class ProcedimientoDocumento(models.Model):
    procedimiento = models.ForeignKey(Procedimiento, on_delete=models.CASCADE)
    documento = models.ForeignKey(Documento, on_delete=models.CASCADE)

    class Meta:
        db_table = "process_procedimiento_documento"
        unique_together = [("procedimiento", "documento")]
