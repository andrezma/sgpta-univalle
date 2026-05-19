import uuid
from django.db import models
from django.core.exceptions import ValidationError


class RolResponsable(models.TextChoices):
    LIDER_TECNICO = "LIDER_TECNICO", "Líder Técnico"
    LIDER_FUNCIONAL = "LIDER_FUNCIONAL", "Líder Funcional"
    DESARROLLADOR = "DESARROLLADOR", "Desarrollador"
    SOPORTE = "SOPORTE", "Soporte"


class Persona(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    nombres = models.CharField(max_length=100)
    apellidos = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    telefono = models.CharField(max_length=20, blank=True)
    cargo = models.CharField(max_length=200)
    dependencia = models.CharField(max_length=200)
    estado = models.BooleanField(default=True)
    foto = models.ImageField(upload_to="personas/", null=True, blank=True)

    class Meta:
        db_table = "person_persona"
        ordering = ["apellidos", "nombres"]

    def __str__(self):
        return f"{self.nombres} {self.apellidos}"


class SistemaResponsable(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    sistema = models.ForeignKey(
        "system.Sistema", on_delete=models.CASCADE, related_name="responsables"
    )
    persona = models.ForeignKey(
        Persona,
        null=True,
        blank=True,
        on_delete=models.SET_NULL,
        related_name="responsabilidades",
    )
    proveedor = models.ForeignKey(
        "vendor.Proveedor",
        null=True,
        blank=True,
        on_delete=models.SET_NULL,
        related_name="responsabilidades",
    )
    rol = models.CharField(max_length=20, choices=RolResponsable.choices)
    es_principal = models.BooleanField(default=False)
    notas = models.TextField(blank=True)

    class Meta:
        db_table = "person_sistema_responsable"

    def __str__(self):
        quien = str(self.persona) if self.persona_id else str(self.proveedor)
        return f"{quien} — {self.rol} — {self.sistema}"

    def clean(self):
        # RF-30: responsable es persona XOR proveedor
        if bool(self.persona_id) == bool(self.proveedor_id):
            raise ValidationError(
                "El responsable debe ser persona o proveedor, no ambos ni ninguno."
            )
        # RF-31: Líder Funcional siempre es persona interna
        if self.rol == RolResponsable.LIDER_FUNCIONAL and not self.persona_id:
            raise ValidationError("El Líder Funcional debe ser una persona interna.")
