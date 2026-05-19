# ADR-0002 — Stack Tecnológico

| Campo       | Valor         |
|-------------|---------------|
| Estado      | ✅ Aprobado    |
| Fecha       | 2026-05-15    |

---

## Decisión

| Capa        | Tecnología                          | Versión objetivo |
|-------------|-------------------------------------|-----------------|
| Backend     | Python + Django + Django REST Framework | Python 3.12 / Django 5.x / DRF 3.15 |
| Frontend    | React + Vite + TypeScript           | React 18 / Vite 5 |
| Base de datos | PostgreSQL                        | 16               |
| ORM         | Django ORM (nativo)                 | Django 5.x       |
| Migraciones | Django Migrations (nativo)          | Django 5.x       |

---

## Librerías Backend Clave

| Propósito                    | Librería                         |
|------------------------------|----------------------------------|
| API REST                     | djangorestframework              |
| Autenticación JWT            | djangorestframework-simplejwt    |
| Documentación OpenAPI        | drf-spectacular                  |
| Permisos granulares (RBAC)   | django-guardian o permisos DRF   |
| Full-text search PostgreSQL  | django.contrib.postgres (nativo) |
| Generación PDF               | WeasyPrint o ReportLab           |
| Generación Excel             | openpyxl                         |
| Importación Excel/CSV        | openpyxl + pandas (opcional)     |
| Envío de emails              | Django email (nativo) + SMTP     |
| Tareas programadas (cron)    | APScheduler (in-process, sin broker) |
| CORS                         | django-cors-headers              |
| Variables de entorno         | python-decouple o django-environ |
| Servidor desarrollo          | Django runserver                 |
| Servidor producción          | Gunicorn + Uvicorn (ASGI)        |

## Librerías Frontend Clave

| Propósito                    | Librería                         |
|------------------------------|----------------------------------|
| Framework UI                 | React 18 + TypeScript            |
| Build tool                   | Vite 5                           |
| Enrutamiento                 | React Router v6                  |
| Estado global                | Zustand o React Query (TanStack) |
| HTTP Client                  | Axios o TanStack Query           |
| Grafo interactivo (RF-56-64) | Cytoscape.js o React Flow        |
| Gráficos dashboard           | Recharts o Chart.js              |
| Componentes UI               | A definir en etapa 2.C           |
| Formularios                  | React Hook Form + Zod            |
| Exportación grafo PNG/SVG    | html-to-image o canvas nativo    |

## Decisiones Técnicas Relevantes

- **Tareas programadas:** APScheduler embebido en Django (sin Celery/broker) → mantiene los 3 servicios
- **Full-text search:** `django.contrib.postgres.search` con `pg_trgm` → sin Elasticsearch
- **Caché:** Django cache framework con backend de memoria o filesystem → sin Redis en MVP
- **Emails:** Django `send_mail` con SMTP configurable → sin servicio adicional
- **PDF:** generación síncrona en el request (reportes <10s según RNF-05)

## Decisiones Adicionales (post-revisión Etapa 3)

### Librería de Grafo
- **Decisión:** `Cytoscape.js` + `react-cytoscapejs`
- **Justificación:** Soporta 1000+ nodos con rendimiento aceptable en cliente; React Flow está optimizado para diagramas de flujo, no grafos de red. Cytoscape incluye layouts automáticos (cola, fcose) y exportación nativa PNG/SVG.
- **Mitigación de rendimiento:** lazy loading de nodos por eje + filtros pre-aplicados por defecto al abrir el grafo (no cargar los 500 nodos de golpe).

### Rate Limiting y Throttling
- **Decisión:** `djangorestframework` Throttling nativo
- **Configuración:** `AnonRateThrottle: 100/day`, `UserRateThrottle: 1000/hour`, `LoginRateThrottle: 5/5min` (bloqueo 15 min tras 5 fallos — RNF-19)
- **Librería adicional:** `django-axes` para bloqueo de IP en login fallido

### Full-text Search con PostgreSQL
- **Decisión:** `django.contrib.postgres.search` + extensión `pg_trgm`
- **Validación de escala:** `pg_trgm` con índice GIN soporta búsquedas en <200ms sobre 100K+ registros de texto. Para 20K procedimientos es suficiente sin Elasticsearch.
- **Índices requeridos:** `GinIndex` en campos `nombre`, `descripción`, `código` de todas las entidades principales.

### Contratos por Proveedor (RF-39)
- **Decisión:** N:M — un proveedor puede tener múltiples contratos (histórico + activo). Solo 1 contrato por proveedor puede estar en estado `ACTIVO` a la vez. Los demás son `HISTÓRICO` o `VENCIDO`.

### Sistemas Críticos vs Criticidad Manual (RF-25 vs RF-21)
- **Decisión:** Son dos dimensiones independientes:
  - `criticidad` (RF-21): campo manual del usuario — Crítica/Alta/Media/Baja
  - `es_critico_calculado` (RF-25): booleano automático — True si tiene ≥10 procedimientos
  - El dashboard muestra ambas dimensiones por separado

### Exportación JSON (RF-81)
- **Decisión:** Exportación de datos crudos (sin formato visual). Estructura: array de objetos con todos los campos de la entidad más sus relaciones directas. Útil para integraciones y respaldos.

### Actualización de Métricas Dashboard (RF-55)
- **Decisión:** Polling cada 30 segundos desde el frontend (no WebSocket). Django no requiere ASGI para esto. Revisable si la carga lo justifica.

## Consecuencias
- Stack Python en backend: aprovecha ecosistema de librerías de datos y reportes
- Django ORM: migraciones versionadas, reversibles, nativas → cumple RNF-60
- APScheduler in-process: simple, sin broker; si la carga crece → migrar a Celery
- SPA en frontend: carga inicial única, luego navegación instantánea entre módulos
- Cytoscape.js: renderizado cliente con lazy loading → RNF-03 (<5s para 500 nodos) alcanzable
