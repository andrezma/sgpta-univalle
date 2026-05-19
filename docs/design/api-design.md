# Diseño de API REST — SGPTA
Django REST Framework 3.15 | Base URL: `/api/v1` | 2026-05-19

---

## Convenciones Globales

| Aspecto | Decisión |
|---------|----------|
| Formato | JSON (`Content-Type: application/json`) |
| Autenticación | JWT Bearer — `Authorization: Bearer <access_token>` |
| Paginación | `?page=1&page_size=20` — respuesta con `count`, `next`, `previous`, `results` |
| Filtros | Query params (`?estado=ACTIVO&tipo=SAAS`) |
| Búsqueda | `?search=<término>` — activa pg_trgm en los campos indexados |
| Ordenamiento | `?ordering=nombre` / `?ordering=-fecha` |
| Errores | `{ "detail": "..." }` (DRF estándar) o `{ "field": ["msg"] }` (validación) |
| Códigos HTTP | 200 OK, 201 Created, 204 No Content, 400 Bad Request, 401 Unauthorized, 403 Forbidden, 404 Not Found |
| IDs | UUID v4 en todos los recursos |
| Rate limit | Anónimo: 100/día — Autenticado: 1000/hora — Login: 10/min |

---

## Módulo 1 — Autenticación (`/api/v1/auth/`)

### Endpoints

| Método | Ruta | Descripción | Roles |
|--------|------|-------------|-------|
| POST | `/auth/login/` | Obtener par de tokens JWT | Público |
| POST | `/auth/token/refresh/` | Renovar access token | Público |
| POST | `/auth/logout/` | Invalidar refresh token | Autenticado |
| GET | `/auth/me/` | Perfil del usuario actual | Autenticado |
| PATCH | `/auth/me/` | Actualizar perfil propio | Autenticado |
| POST | `/auth/password/change/` | Cambiar contraseña | Autenticado |
| POST | `/auth/password/reset/` | Solicitar reset por email | Público |
| POST | `/auth/password/reset/confirm/` | Confirmar reset con token | Público |
| GET | `/auth/users/` | Listar usuarios | ADMINISTRADOR |
| POST | `/auth/users/` | Crear usuario | ADMINISTRADOR |
| GET | `/auth/users/{id}/` | Detalle usuario | ADMINISTRADOR |
| PATCH | `/auth/users/{id}/` | Actualizar usuario | ADMINISTRADOR |
| DELETE | `/auth/users/{id}/` | Desactivar usuario (soft) | ADMINISTRADOR |

### Payload: POST `/auth/login/`
```json
Request:  { "username": "jramirez", "password": "..." }
Response: { "access": "<jwt>", "refresh": "<jwt>",
            "user": { "id": "uuid", "username": "jramirez", "email": "...", "rol": "ANALISTA" } }
```

### Payload: GET `/auth/me/`
```json
{ "id": "uuid", "username": "jramirez", "email": "...", "rol": "ANALISTA",
  "is_active": true, "created_at": "2026-05-19T..." }
```

### Payload: GET `/auth/users/`
```json
{ "count": 12, "next": null, "previous": null,
  "results": [ { "id": "...", "username": "...", "email": "...", "rol": "...", "is_active": true } ] }
```

---

## Módulo 2 — Procesos (`/api/v1/process/`)

### Endpoints

| Método | Ruta | Descripción | Roles |
|--------|------|-------------|-------|
| GET | `/process/ejes/` | Listar ejes | Todos |
| POST | `/process/ejes/` | Crear eje | ADMINISTRADOR, ANALISTA |
| GET | `/process/ejes/{id}/` | Detalle eje | Todos |
| PUT/PATCH | `/process/ejes/{id}/` | Actualizar eje | ADMINISTRADOR, ANALISTA |
| DELETE | `/process/ejes/{id}/` | Eliminar eje | ADMINISTRADOR |
| GET | `/process/ejes/{id}/procesos/` | Procesos del eje | Todos |
| GET | `/process/procesos/` | Listar procesos | Todos |
| POST | `/process/procesos/` | Crear proceso | ADMINISTRADOR, ANALISTA |
| GET | `/process/procesos/{id}/` | Detalle proceso | Todos |
| PUT/PATCH | `/process/procesos/{id}/` | Actualizar proceso | ADMINISTRADOR, ANALISTA |
| DELETE | `/process/procesos/{id}/` | Eliminar proceso | ADMINISTRADOR |
| GET | `/process/procesos/{id}/subprocesos/` | Subprocesos del proceso | Todos |
| GET | `/process/subprocesos/` | Listar subprocesos | Todos |
| POST | `/process/subprocesos/` | Crear subproceso | ADMINISTRADOR, ANALISTA |
| GET | `/process/subprocesos/{id}/` | Detalle subproceso | Todos |
| PUT/PATCH | `/process/subprocesos/{id}/` | Actualizar subproceso | ADMINISTRADOR, ANALISTA |
| DELETE | `/process/subprocesos/{id}/` | Eliminar subproceso | ADMINISTRADOR |
| GET | `/process/subprocesos/{id}/procedimientos/` | Procedimientos del subproceso | Todos |
| GET | `/process/procedimientos/` | Listar procedimientos | Todos |
| POST | `/process/procedimientos/` | Crear procedimiento | ADMINISTRADOR, ANALISTA |
| GET | `/process/procedimientos/{id}/` | Detalle procedimiento | Todos |
| PUT/PATCH | `/process/procedimientos/{id}/` | Actualizar procedimiento | ADMINISTRADOR, ANALISTA |
| DELETE | `/process/procedimientos/{id}/` | Eliminar procedimiento | ADMINISTRADOR |
| GET | `/process/procedimientos/{id}/sistemas/` | Sistemas del procedimiento | Todos |
| GET | `/process/documentos/` | Listar documentos | Todos |
| POST | `/process/documentos/` | Crear documento | ADMINISTRADOR, ANALISTA |
| GET | `/process/documentos/{id}/` | Detalle documento | Todos |
| PUT/PATCH | `/process/documentos/{id}/` | Actualizar documento | ADMINISTRADOR, ANALISTA |
| DELETE | `/process/documentos/{id}/` | Eliminar documento | ADMINISTRADOR |

### Payload: GET `/process/ejes/`
```json
{ "count": 4, "results": [
    { "id": "uuid", "codigo": "E1", "nombre": "Estratégico", "tipo": "ESTRATEGICO",
      "descripcion": "...", "procesos_count": 3 }
]}
```

### Payload: POST `/process/procesos/`
```json
Request:  { "codigo": "P-01", "nombre": "Planeación Institucional",
            "descripcion": "...", "eje": "uuid" }
Response: { "id": "uuid", "codigo": "P-01", "nombre": "...", "eje": { "id": "...", "nombre": "..." } }
```

### Filtros disponibles — Procesos
```
?eje=<uuid>
?search=planeación
?ordering=codigo
```

---

## Módulo 3 — Sistemas (`/api/v1/systems/`)

### Endpoints

| Método | Ruta | Descripción | Roles |
|--------|------|-------------|-------|
| GET | `/systems/` | Listar sistemas | Todos |
| POST | `/systems/` | Crear sistema | ADMINISTRADOR, DIRECTOR_TI |
| GET | `/systems/{id}/` | Detalle sistema | Todos |
| PUT/PATCH | `/systems/{id}/` | Actualizar sistema | ADMINISTRADOR, DIRECTOR_TI |
| DELETE | `/systems/{id}/` | Eliminar sistema | ADMINISTRADOR |
| GET | `/systems/{id}/procedimientos/` | Procedimientos del sistema | Todos |
| POST | `/systems/{id}/procedimientos/` | Asociar procedimiento | ADMINISTRADOR, DIRECTOR_TI |
| DELETE | `/systems/{id}/procedimientos/{proc_id}/` | Desasociar procedimiento | ADMINISTRADOR, DIRECTOR_TI |
| GET | `/systems/{id}/responsables/` | Responsables del sistema | Todos |
| GET | `/systems/stats/` | Estadísticas generales | Todos |
| GET | `/systems/huerfanos/` | Sistemas ≤1 procedimiento | ADMINISTRADOR, DIRECTOR_TI |

### Payload: GET `/systems/`
```json
{ "count": 45, "results": [
    { "id": "uuid", "nombre": "SIA", "tipo": "INTERNO", "estado": "ACTIVO",
      "criticidad": "CRITICA", "es_critico_calculado": true,
      "procedimientos_count": 12, "proveedor": null,
      "fecha_implementacion": "2018-01-15", "costo_anual": "50000000.00" }
]}
```

### Payload: POST `/systems/`
```json
Request:  {
  "nombre": "Banner",
  "tipo": "COMERCIAL",
  "estado": "ACTIVO",
  "criticidad": "ALTA",
  "descripcion": "...",
  "url": "https://banner.univalle.edu.co",
  "version": "9.3.1",
  "fecha_implementacion": "2020-06-01",
  "costo_anual": "120000000.00",
  "proveedor": "uuid"
}
Response: { "id": "uuid", ... }
```

### Payload: POST `/systems/{id}/procedimientos/`
```json
Request:  { "procedimiento": "uuid", "es_principal": true }
Response: { "procedimiento": { "id": "...", "descripcion": "..." }, "es_principal": true }
```

### Filtros disponibles — Sistemas
```
?tipo=SAAS&estado=ACTIVO
?criticidad=CRITICA
?es_critico_calculado=true
?proveedor=<uuid>
?search=banner
?ordering=-costo_anual
```

---

## Módulo 4 — Personas (`/api/v1/persons/`)

### Endpoints

| Método | Ruta | Descripción | Roles |
|--------|------|-------------|-------|
| GET | `/persons/` | Listar personas | Todos |
| POST | `/persons/` | Crear persona | ADMINISTRADOR, DIRECTOR_TI |
| GET | `/persons/{id}/` | Detalle persona | Todos |
| PUT/PATCH | `/persons/{id}/` | Actualizar persona | ADMINISTRADOR, DIRECTOR_TI |
| DELETE | `/persons/{id}/` | Eliminar persona | ADMINISTRADOR |
| GET | `/persons/{id}/sistemas/` | Sistemas donde es responsable | Todos |
| GET | `/persons/responsables/` | Listar asignaciones responsable | Todos |
| POST | `/persons/responsables/` | Crear asignación | ADMINISTRADOR, DIRECTOR_TI |
| GET | `/persons/responsables/{id}/` | Detalle asignación | Todos |
| PATCH | `/persons/responsables/{id}/` | Actualizar asignación | ADMINISTRADOR, DIRECTOR_TI |
| DELETE | `/persons/responsables/{id}/` | Eliminar asignación | ADMINISTRADOR, DIRECTOR_TI |

### Payload: GET `/persons/`
```json
{ "count": 30, "results": [
    { "id": "uuid", "nombres": "Andrés", "apellidos": "Martínez",
      "email": "andres.martinez@correounivalle.edu.co",
      "cargo": "Líder de TI", "dependencia": "DITIC", "estado": true,
      "foto": "/media/personas/uuid.jpg" }
]}
```

### Payload: POST `/persons/responsables/`
```json
Request:  {
  "sistema": "uuid",
  "persona": "uuid",
  "proveedor": null,
  "rol": "LIDER_TECNICO",
  "es_principal": true,
  "notas": ""
}
```
> Validación RF-30: `persona XOR proveedor` — exactamente uno de los dos debe ser no-null.
> Validación RF-31: `rol=LIDER_FUNCIONAL` requiere `persona` (no proveedor).

---

## Módulo 5 — Proveedores (`/api/v1/vendors/`)

### Endpoints

| Método | Ruta | Descripción | Roles |
|--------|------|-------------|-------|
| GET | `/vendors/` | Listar proveedores | Todos |
| POST | `/vendors/` | Crear proveedor | ADMINISTRADOR, DIRECTOR_TI |
| GET | `/vendors/{id}/` | Detalle proveedor | Todos |
| PUT/PATCH | `/vendors/{id}/` | Actualizar proveedor | ADMINISTRADOR, DIRECTOR_TI |
| DELETE | `/vendors/{id}/` | Eliminar proveedor | ADMINISTRADOR |
| GET | `/vendors/{id}/contratos/` | Contratos del proveedor | Todos |
| GET | `/vendors/{id}/sistemas/` | Sistemas del proveedor | Todos |
| GET | `/vendors/contratos/` | Listar todos los contratos | ADMINISTRADOR, DIRECTOR_TI |
| POST | `/vendors/contratos/` | Crear contrato | ADMINISTRADOR, DIRECTOR_TI |
| GET | `/vendors/contratos/{id}/` | Detalle contrato | ADMINISTRADOR, DIRECTOR_TI |
| PATCH | `/vendors/contratos/{id}/` | Actualizar contrato | ADMINISTRADOR, DIRECTOR_TI |
| DELETE | `/vendors/contratos/{id}/` | Eliminar contrato | ADMINISTRADOR |
| GET | `/vendors/contratos/proximos_vencer/` | Contratos ≤90 días | Todos |
| GET | `/vendors/alertas/` | Listar alertas de vencimiento | Todos |
| PATCH | `/vendors/alertas/{id}/notificado/` | Marcar alerta como notificada | ADMINISTRADOR, DIRECTOR_TI |

### Payload: POST `/vendors/contratos/`
```json
Request:  {
  "proveedor": "uuid",
  "tipo": "LICENCIA",
  "vigencia_desde": "2026-01-01",
  "vigencia_hasta": "2026-12-31",
  "monto": "85000000.00",
  "estado": "ACTIVO",
  "archivo_pdf": null
}
```
> Validación RF-40: Solo 1 contrato con `estado=ACTIVO` por proveedor. El serializer verifica y devuelve 400 si ya existe uno activo.

### Payload: GET `/vendors/contratos/proximos_vencer/`
```json
{ "count": 3, "results": [
    { "id": "uuid", "proveedor": { "id": "...", "nombre": "Oracle Colombia" },
      "tipo": "LICENCIA", "vigencia_hasta": "2026-06-15",
      "dias_restantes": 27, "severidad": "ALTA", "monto": "85000000.00" }
]}
```

---

## Módulo 6 — Analítica (`/api/v1/analytics/`)

> Solo lectura. Polling desde frontend cada 30s para el dashboard.

### Endpoints

| Método | Ruta | Descripción | Roles |
|--------|------|-------------|-------|
| GET | `/analytics/dashboard/` | KPIs principales | Todos |
| GET | `/analytics/sistemas/por_tipo/` | Distribución por tipo | Todos |
| GET | `/analytics/sistemas/por_estado/` | Distribución por estado | Todos |
| GET | `/analytics/sistemas/por_criticidad/` | Distribución por criticidad | Todos |
| GET | `/analytics/procesos/cobertura/` | % procesos con sistemas | Todos |
| GET | `/analytics/contratos/estado/` | Contratos por estado | Todos |
| GET | `/analytics/contratos/costo_anual/` | Costo total y por proveedor | ADMINISTRADOR, DIRECTOR_TI |
| GET | `/analytics/responsables/por_rol/` | Distribución por rol | Todos |

### Payload: GET `/analytics/dashboard/`
```json
{
  "total_sistemas": 45,
  "sistemas_activos": 38,
  "sistemas_criticos": 12,
  "sistemas_huerfanos": 3,
  "total_procesos": 24,
  "total_subprocesos": 87,
  "total_procedimientos": 312,
  "total_proveedores": 18,
  "contratos_activos": 14,
  "contratos_proximos_vencer": 3,
  "costo_total_anual": "1250000000.00",
  "alertas_pendientes": 2,
  "last_updated": "2026-05-19T10:30:00Z"
}
```

---

## Módulo 7 — Grafo (`/api/v1/graph/`)

> Solo lectura. Nodos y aristas para Cytoscape.js.

### Endpoints

| Método | Ruta | Descripción | Roles |
|--------|------|-------------|-------|
| GET | `/graph/` | Grafo completo | Todos |
| GET | `/graph/?eje=<uuid>` | Grafo filtrado por eje | Todos |
| GET | `/graph/?sistema=<uuid>` | Subgrafo de un sistema | Todos |
| GET | `/graph/nodos/` | Solo nodos (sin aristas) | Todos |

### Payload: GET `/graph/`
```json
{
  "nodes": [
    { "data": { "id": "eje-uuid", "label": "Estratégico", "type": "eje" } },
    { "data": { "id": "proc-uuid", "label": "Planeación", "type": "proceso" } },
    { "data": { "id": "sis-uuid", "label": "SIA", "type": "sistema", "criticidad": "CRITICA" } }
  ],
  "edges": [
    { "data": { "id": "e1", "source": "eje-uuid", "target": "proc-uuid", "type": "tiene" } },
    { "data": { "id": "e2", "source": "proc-uuid", "target": "sis-uuid", "type": "usa" } }
  ],
  "meta": { "total_nodes": 120, "total_edges": 95, "filtered_by": "eje" }
}
```

---

## Módulo 8 — Búsqueda (`/api/v1/search/`)

> pg_trgm con GIN index. Resultado unificado cross-entity.

### Endpoints

| Método | Ruta | Descripción | Roles |
|--------|------|-------------|-------|
| GET | `/search/?q=<término>` | Búsqueda global | Todos |
| GET | `/search/?q=<término>&tipo=sistema` | Búsqueda por tipo | Todos |
| GET | `/search/suggest/?q=<término>` | Sugerencias autocomplete | Todos |

### Parámetros
```
?q=banner          # término de búsqueda (mín. 3 caracteres)
?tipo=sistema      # filtro: proceso | subproceso | procedimiento | sistema | persona | proveedor
?page=1&page_size=10
```

### Payload: GET `/search/?q=banner`
```json
{ "count": 4, "results": [
    { "tipo": "sistema", "id": "uuid", "titulo": "Banner Académico",
      "descripcion": "Sistema de gestión académica...", "score": 0.92,
      "url": "/api/v1/systems/uuid/" },
    { "tipo": "proveedor", "id": "uuid", "titulo": "Ellucian Banner",
      "descripcion": "Proveedor del sistema Banner...", "score": 0.78,
      "url": "/api/v1/vendors/uuid/" }
]}
```

---

## Módulo 9 — Reportes (`/api/v1/reports/`)

### Endpoints

| Método | Ruta | Descripción | Roles |
|--------|------|-------------|-------|
| GET | `/reports/tipos/` | Tipos de reporte disponibles | Autenticado |
| POST | `/reports/generar/` | Generar reporte | ADMINISTRADOR, DIRECTOR_TI, ANALISTA |
| GET | `/reports/` | Listar reportes generados | Autenticado |
| GET | `/reports/{id}/` | Detalle + estado de generación | Autenticado |
| GET | `/reports/{id}/descargar/` | Descargar archivo | Autenticado |
| DELETE | `/reports/{id}/` | Eliminar reporte | ADMINISTRADOR |

### Payload: POST `/reports/generar/`
```json
Request:  {
  "tipo": "INVENTARIO_SISTEMAS",
  "formato": "PDF",
  "filtros": { "estado": "ACTIVO", "criticidad": "CRITICA" },
  "titulo_personalizado": "Reporte Consejo Directivo — Mayo 2026"
}
Response: { "id": "uuid", "estado": "GENERANDO", "creado_en": "..." }
```

### Tipos de reporte disponibles
| Código | Descripción | Formatos |
|--------|-------------|---------|
| INVENTARIO_SISTEMAS | Inventario completo de sistemas TI | PDF, Excel |
| MAPA_PROCESOS | Mapa de procesos con sistemas asociados | PDF |
| CONTRATOS_VENCER | Contratos próximos a vencer | PDF, Excel |
| SISTEMAS_CRITICOS | Sistemas críticos y responsables | PDF, Excel |
| HUERFANOS | Sistemas sin procedimientos | Excel |
| DASHBOARD_EJECUTIVO | Reporte ejecutivo con KPIs | PDF |

---

## Módulo 10 — Importación/Exportación (`/api/v1/import-export/`)

### Endpoints

| Método | Ruta | Descripción | Roles |
|--------|------|-------------|-------|
| GET | `/import-export/plantillas/` | Descargar plantillas Excel | ADMINISTRADOR, ANALISTA |
| POST | `/import-export/importar/` | Importar desde Excel/CSV | ADMINISTRADOR, ANALISTA |
| GET | `/import-export/importaciones/` | Historial de importaciones | ADMINISTRADOR |
| GET | `/import-export/importaciones/{id}/` | Detalle + errores de importación | ADMINISTRADOR |
| GET | `/import-export/exportar/` | Exportar datos | Autenticado |

### Payload: POST `/import-export/importar/`
```
Content-Type: multipart/form-data
archivo: <file.xlsx>
entidad: sistemas   # sistemas | procesos | personas | proveedores
modo: VALIDAR_SOLO  # VALIDAR_SOLO | IMPORTAR
```

### Payload Response (VALIDAR_SOLO):
```json
{
  "entidad": "sistemas",
  "modo": "VALIDAR_SOLO",
  "filas_totales": 45,
  "filas_validas": 43,
  "errores": [
    { "fila": 12, "campo": "tipo", "error": "Valor 'CLOUD' no es un tipo válido. Opciones: INTERNO, COMERCIAL, OPEN_SOURCE, SAAS" },
    { "fila": 28, "campo": "proveedor_nit", "error": "NIT '900123456-1' no encontrado en proveedores registrados" }
  ]
}
```

### Payload: GET `/import-export/exportar/`
```
?entidad=sistemas&formato=excel
?entidad=completo&formato=json   # exportación completa con relaciones
```

---

## Estructura de Errores Estándar

```json
// Error de validación (400)
{
  "nombre": ["Este campo es requerido."],
  "tipo": ["\"NUBE\" no es una opción válida."]
}

// Error de negocio (400)
{
  "detail": "El responsable debe ser persona o proveedor, no ambos ni ninguno."
}

// No autorizado (401)
{ "detail": "Las credenciales de autenticación no se proveyeron." }

// Prohibido (403)
{ "detail": "No tienes permiso para realizar esta acción." }

// No encontrado (404)
{ "detail": "No encontrado." }
```

---

## Configuración de Throttling

```python
# config/settings/base.py
REST_FRAMEWORK = {
    'DEFAULT_THROTTLE_CLASSES': [
        'rest_framework.throttling.AnonRateThrottle',
        'rest_framework.throttling.UserRateThrottle',
    ],
    'DEFAULT_THROTTLE_RATES': {
        'anon': '100/day',
        'user': '1000/hour',
        'login': '10/min',   # aplicado en /auth/login/ con ScopedRateThrottle
    }
}
```

---

## Registro de URLs (resumen)

```python
# config/urls.py
urlpatterns = [
    path('api/v1/auth/',          include('apps.auth.urls')),
    path('api/v1/process/',       include('apps.process.urls')),
    path('api/v1/systems/',       include('apps.system.urls')),
    path('api/v1/persons/',       include('apps.person.urls')),
    path('api/v1/vendors/',       include('apps.vendor.urls')),
    path('api/v1/analytics/',     include('apps.analytics.urls')),
    path('api/v1/graph/',         include('apps.graph.urls')),
    path('api/v1/search/',        include('apps.search.urls')),
    path('api/v1/reports/',       include('apps.report.urls')),
    path('api/v1/import-export/', include('apps.import_export.urls')),
]
```
