# Esquema de Base de Datos — SGPTA
PostgreSQL 16 | Django ORM | 2026-05-19

---

## Diagrama Entidad-Relación

```mermaid
erDiagram

  %% ── AUTH ────────────────────────────────────────────────────────
  Usuario {
    uuid      id          PK
    varchar   username    UK
    varchar   email       UK
    varchar   password
    varchar   rol
    boolean   is_active
    timestamp created_at
    timestamp updated_at
  }

  %% ── PROCESO ─────────────────────────────────────────────────────
  Eje {
    uuid      id
    varchar   codigo      UK
    varchar   nombre
    text      descripcion
    varchar   tipo
  }

  Proceso {
    uuid      id
    varchar   codigo
    varchar   nombre
    text      descripcion
    uuid      eje_id      FK
  }

  Subproceso {
    uuid      id
    varchar   codigo
    varchar   nombre
    text      descripcion
    uuid      proceso_id  FK
  }

  Procedimiento {
    uuid      id
    text      descripcion
    int       orden
    uuid      subproceso_id FK
  }

  Documento {
    uuid      id
    varchar   codigo      UK
    varchar   titulo
    varchar   version
    date      fecha
    varchar   estado
  }

  ProcedimientoDocumento {
    uuid      procedimiento_id FK
    uuid      documento_id     FK
  }

  %% ── SISTEMA ──────────────────────────────────────────────────────
  Sistema {
    uuid      id
    varchar   nombre
    varchar   tipo
    text      descripcion
    varchar   url
    varchar   version
    varchar   estado
    varchar   criticidad
    date      fecha_implementacion
    decimal   costo_anual
    boolean   es_critico_calculado
    uuid      proveedor_id FK "nullable"
  }

  ProcedimientoSistema {
    uuid      procedimiento_id FK
    uuid      sistema_id       FK
    boolean   es_principal
  }

  %% ── PERSONA ─────────────────────────────────────────────────────
  Persona {
    uuid      id
    varchar   nombres
    varchar   apellidos
    varchar   email       UK
    varchar   telefono
    varchar   cargo
    varchar   dependencia
    boolean   estado
    varchar   foto
  }

  SistemaResponsable {
    uuid      id
    uuid      sistema_id   FK
    uuid      persona_id   FK "nullable — XOR con proveedor_id"
    uuid      proveedor_id FK "nullable — XOR con persona_id"
    varchar   rol
    boolean   es_principal
    text      notas
  }

  %% ── PROVEEDOR ───────────────────────────────────────────────────
  Proveedor {
    uuid      id
    varchar   nombre
    varchar   nit         UK
    varchar   email
    varchar   telefono
    varchar   web
    text      direccion
  }

  Contrato {
    uuid      id
    uuid      proveedor_id FK
    varchar   tipo
    date      vigencia_desde
    date      vigencia_hasta
    decimal   monto
    varchar   estado
    varchar   archivo_pdf
    timestamp created_at
  }

  AlertaContrato {
    uuid      id
    uuid      contrato_id  FK
    int       dias_restantes
    varchar   severidad
    boolean   notificado
    timestamp fecha_alerta
  }

  %% ── RELACIONES ───────────────────────────────────────────────────
  Eje          ||--o{ Proceso              : "tiene"
  Proceso      ||--o{ Subproceso           : "tiene"
  Subproceso   ||--o{ Procedimiento        : "tiene"
  Procedimiento }o--o{ Documento           : "ProcedimientoDocumento"
  Procedimiento }o--o{ Sistema             : "ProcedimientoSistema"
  Sistema      }o--o| Proveedor            : "proveedor principal"
  Proveedor    ||--o{ Contrato             : "tiene"
  Contrato     ||--o{ AlertaContrato       : "genera"
  Sistema      ||--o{ SistemaResponsable   : "tiene"
  Persona      ||--o{ SistemaResponsable   : "es responsable de"
  Proveedor    ||--o{ SistemaResponsable   : "es responsable de"
```

---

## Detalle de Modelos Django

### `apps/auth/models.py`
```python
class Rol(models.TextChoices):
    ADMINISTRADOR = 'ADMINISTRADOR'
    ANALISTA      = 'ANALISTA'
    CONSULTOR     = 'CONSULTOR'
    DIRECTOR_TI   = 'DIRECTOR_TI'

class Usuario(AbstractBaseUser, PermissionsMixin):
    id         = models.UUIDField(primary_key=True, default=uuid.uuid4)
    username   = models.CharField(max_length=50, unique=True)
    email      = models.EmailField(unique=True)
    rol        = models.CharField(max_length=20, choices=Rol.choices)
    is_active  = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
```

### `apps/process/models.py`
```python
class TipoEje(models.TextChoices):
    ESTRATEGICO       = 'ESTRATEGICO'
    MISIONAL          = 'MISIONAL'
    SOPORTE           = 'SOPORTE'
    CONTROL_EVALUACION = 'CONTROL_EVALUACION'

class Eje(models.Model):
    id          = models.UUIDField(primary_key=True, default=uuid.uuid4)
    codigo      = models.CharField(max_length=10, unique=True)
    nombre      = models.CharField(max_length=100)
    descripcion = models.TextField(blank=True)
    tipo        = models.CharField(max_length=30, choices=TipoEje.choices)

class Proceso(models.Model):
    id          = models.UUIDField(primary_key=True, default=uuid.uuid4)
    codigo      = models.CharField(max_length=20)
    nombre      = models.CharField(max_length=200)
    descripcion = models.TextField(blank=True)
    eje         = models.ForeignKey(Eje, on_delete=models.PROTECT, related_name='procesos')
    class Meta:
        unique_together = [('codigo', 'eje')]

class Subproceso(models.Model):
    id          = models.UUIDField(primary_key=True, default=uuid.uuid4)
    codigo      = models.CharField(max_length=20)
    nombre      = models.CharField(max_length=200)
    descripcion = models.TextField(blank=True)
    proceso     = models.ForeignKey(Proceso, on_delete=models.PROTECT, related_name='subprocesos')
    class Meta:
        unique_together = [('codigo', 'proceso')]

class Procedimiento(models.Model):
    id            = models.UUIDField(primary_key=True, default=uuid.uuid4)
    descripcion   = models.TextField()
    orden         = models.PositiveIntegerField()
    subproceso    = models.ForeignKey(Subproceso, on_delete=models.PROTECT, related_name='procedimientos')
    class Meta:
        unique_together = [('orden', 'subproceso')]
        ordering = ['orden']

class EstadoDocumento(models.TextChoices):
    VIGENTE     = 'VIGENTE'
    OBSOLETO    = 'OBSOLETO'
    EN_REVISION = 'EN_REVISION'

class Documento(models.Model):
    id            = models.UUIDField(primary_key=True, default=uuid.uuid4)
    codigo        = models.CharField(max_length=20, unique=True)   # MP-XX-YY-ZZ
    titulo        = models.CharField(max_length=300)
    version       = models.CharField(max_length=20)
    fecha         = models.DateField()
    estado        = models.CharField(max_length=20, choices=EstadoDocumento.choices)
    procedimientos = models.ManyToManyField(Procedimiento, through='ProcedimientoDocumento',
                                            related_name='documentos')

class ProcedimientoDocumento(models.Model):
    procedimiento = models.ForeignKey(Procedimiento, on_delete=models.CASCADE)
    documento     = models.ForeignKey(Documento, on_delete=models.CASCADE)
    class Meta:
        unique_together = [('procedimiento', 'documento')]
```

### `apps/system/models.py`
```python
class TipoSistema(models.TextChoices):
    INTERNO     = 'INTERNO'
    COMERCIAL   = 'COMERCIAL'
    OPEN_SOURCE = 'OPEN_SOURCE'
    SAAS        = 'SAAS'

class EstadoSistema(models.TextChoices):
    ACTIVO        = 'ACTIVO'
    INACTIVO      = 'INACTIVO'
    DEPRECADO     = 'DEPRECADO'
    EN_EVALUACION = 'EN_EVALUACION'

class Criticidad(models.TextChoices):
    CRITICA = 'CRITICA'
    ALTA    = 'ALTA'
    MEDIA   = 'MEDIA'
    BAJA    = 'BAJA'

class Sistema(models.Model):
    id                   = models.UUIDField(primary_key=True, default=uuid.uuid4)
    nombre               = models.CharField(max_length=200)
    tipo                 = models.CharField(max_length=20, choices=TipoSistema.choices)
    descripcion          = models.TextField(blank=True)
    url                  = models.URLField(blank=True)
    version              = models.CharField(max_length=50, blank=True)
    estado               = models.CharField(max_length=20, choices=EstadoSistema.choices)
    criticidad           = models.CharField(max_length=10, choices=Criticidad.choices)
    fecha_implementacion = models.DateField(null=True, blank=True)
    costo_anual          = models.DecimalField(max_digits=15, decimal_places=2, null=True, blank=True)
    es_critico_calculado = models.BooleanField(default=False)   # ≥10 procedimientos
    proveedor            = models.ForeignKey('vendor.Proveedor', null=True, blank=True,
                                             on_delete=models.SET_NULL, related_name='sistemas')
    procedimientos       = models.ManyToManyField('process.Procedimiento',
                                                  through='ProcedimientoSistema',
                                                  related_name='sistemas')

class ProcedimientoSistema(models.Model):
    procedimiento = models.ForeignKey('process.Procedimiento', on_delete=models.CASCADE)
    sistema       = models.ForeignKey(Sistema, on_delete=models.CASCADE)
    es_principal  = models.BooleanField(default=False)
    class Meta:
        unique_together = [('procedimiento', 'sistema')]
```

### `apps/person/models.py`
```python
class RolResponsable(models.TextChoices):
    LIDER_TECNICO    = 'LIDER_TECNICO'
    LIDER_FUNCIONAL  = 'LIDER_FUNCIONAL'
    DESARROLLADOR    = 'DESARROLLADOR'
    SOPORTE          = 'SOPORTE'

class Persona(models.Model):
    id          = models.UUIDField(primary_key=True, default=uuid.uuid4)
    nombres     = models.CharField(max_length=100)
    apellidos   = models.CharField(max_length=100)
    email       = models.EmailField(unique=True)
    telefono    = models.CharField(max_length=20, blank=True)
    cargo       = models.CharField(max_length=200)
    dependencia = models.CharField(max_length=200)
    estado      = models.BooleanField(default=True)
    foto        = models.ImageField(upload_to='personas/', null=True, blank=True)

class SistemaResponsable(models.Model):
    id           = models.UUIDField(primary_key=True, default=uuid.uuid4)
    sistema      = models.ForeignKey('system.Sistema', on_delete=models.CASCADE,
                                     related_name='responsables')
    persona      = models.ForeignKey(Persona, null=True, blank=True,
                                     on_delete=models.SET_NULL)
    proveedor    = models.ForeignKey('vendor.Proveedor', null=True, blank=True,
                                     on_delete=models.SET_NULL)
    rol          = models.CharField(max_length=20, choices=RolResponsable.choices)
    es_principal = models.BooleanField(default=False)
    notas        = models.TextField(blank=True)

    def clean(self):
        # RF-30: responsable es persona XOR proveedor
        if bool(self.persona_id) == bool(self.proveedor_id):
            raise ValidationError("El responsable debe ser persona o proveedor, no ambos ni ninguno.")
        # RF-31: Líder Funcional siempre persona interna
        if self.rol == RolResponsable.LIDER_FUNCIONAL and not self.persona_id:
            raise ValidationError("El Líder Funcional debe ser una persona interna.")
```

### `apps/vendor/models.py`
```python
class TipoContrato(models.TextChoices):
    SERVICIO       = 'SERVICIO'
    LICENCIA       = 'LICENCIA'
    SOPORTE        = 'SOPORTE'
    MANTENIMIENTO  = 'MANTENIMIENTO'

class EstadoContrato(models.TextChoices):
    ACTIVO    = 'ACTIVO'
    HISTORICO = 'HISTORICO'
    VENCIDO   = 'VENCIDO'

class SeveridadAlerta(models.TextChoices):
    ALTA  = 'ALTA'   # ≤30 días
    MEDIA = 'MEDIA'  # 31-60 días
    BAJA  = 'BAJA'   # 61-90 días

class Proveedor(models.Model):
    id        = models.UUIDField(primary_key=True, default=uuid.uuid4)
    nombre    = models.CharField(max_length=200)
    nit       = models.CharField(max_length=20, unique=True)
    email     = models.EmailField()
    telefono  = models.CharField(max_length=20, blank=True)
    web       = models.URLField(blank=True)
    direccion = models.TextField(blank=True)

class Contrato(models.Model):
    id             = models.UUIDField(primary_key=True, default=uuid.uuid4)
    proveedor      = models.ForeignKey(Proveedor, on_delete=models.PROTECT,
                                       related_name='contratos')
    tipo           = models.CharField(max_length=20, choices=TipoContrato.choices)
    vigencia_desde = models.DateField()
    vigencia_hasta = models.DateField()
    monto          = models.DecimalField(max_digits=15, decimal_places=2)
    estado         = models.CharField(max_length=10, choices=EstadoContrato.choices,
                                      default=EstadoContrato.ACTIVO)
    archivo_pdf    = models.FileField(upload_to='contratos/', null=True, blank=True)
    created_at     = models.DateTimeField(auto_now_add=True)
    # Constraint: solo 1 ACTIVO por proveedor — validado en serializer

class AlertaContrato(models.Model):
    id             = models.UUIDField(primary_key=True, default=uuid.uuid4)
    contrato       = models.ForeignKey(Contrato, on_delete=models.CASCADE,
                                       related_name='alertas')
    dias_restantes = models.IntegerField()
    severidad      = models.CharField(max_length=5, choices=SeveridadAlerta.choices)
    notificado     = models.BooleanField(default=False)
    fecha_alerta   = models.DateTimeField(auto_now_add=True)
```

---

## Índices PostgreSQL Críticos

```sql
-- Full-text search con pg_trgm (GIN index)
CREATE EXTENSION IF NOT EXISTS pg_trgm;

CREATE INDEX idx_proceso_nombre_trgm     ON process_proceso    USING GIN (nombre gin_trgm_ops);
CREATE INDEX idx_subproceso_nombre_trgm  ON process_subproceso USING GIN (nombre gin_trgm_ops);
CREATE INDEX idx_procedimiento_desc_trgm ON process_procedimiento USING GIN (descripcion gin_trgm_ops);
CREATE INDEX idx_sistema_nombre_trgm     ON system_sistema     USING GIN (nombre gin_trgm_ops);
CREATE INDEX idx_persona_nombres_trgm    ON person_persona     USING GIN (nombres gin_trgm_ops, apellidos gin_trgm_ops);
CREATE INDEX idx_proveedor_nombre_trgm   ON vendor_proveedor   USING GIN (nombre gin_trgm_ops);

-- Filtros frecuentes en dashboards
CREATE INDEX idx_sistema_tipo_estado     ON system_sistema (tipo, estado);
CREATE INDEX idx_sistema_criticidad      ON system_sistema (criticidad);
CREATE INDEX idx_contrato_estado_vigencia ON vendor_contrato (estado, vigencia_hasta);
CREATE INDEX idx_sist_responsable_rol    ON person_sistemaresponsable (sistema_id, rol);
```

---

## Convenciones

| Convención | Decisión |
|-----------|----------|
| PK | UUID v4 (no autoincrement — facilita importaciones y exportaciones) |
| Timestamps | `created_at`, `updated_at` en todas las entidades principales |
| Soft delete | No — eliminación con validación de integridad referencial (`PROTECT`) |
| Nombres de tablas | Django auto: `{app}_{model}` en minúsculas |
| Migraciones | Una por módulo, numeradas secuencialmente, reversibles |
| Fixtures | Solo para datos de prueba — no para producción |
