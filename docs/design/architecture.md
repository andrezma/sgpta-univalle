# Arquitectura — SGPTA
**Modelo C4: Context → Container → Component**
Universidad del Valle | 2026-05-19

---

## Nivel 1 — Contexto del Sistema

```mermaid
C4Context
  title Sistema SGPTA — Contexto

  Person(director_plan, "Director de Planeación", "Consulta KPIs, genera reportes ejecutivos para el Consejo Directivo")
  Person(analista, "Analista de Procesos", "Documenta y mantiene la jerarquía de procesos y sistemas")
  Person(consultor, "Consultor / Auditor", "Solo lectura: consulta procesos, sistemas y reportes")
  Person(director_ti, "Director de TI", "Gestiona inventario tecnológico, responsables y contratos")

  System(sgpta, "SGPTA", "Sistema de Gestión de Procesos y Arquitectura Tecnológica Universitaria. Documenta, gestiona y visualiza la arquitectura de procesos y sistemas TI de la Universidad del Valle.")

  System_Ext(smtp, "Servidor SMTP", "Envía notificaciones de vencimiento de contratos y recuperación de contraseñas")
  System_Ext(browser, "Navegador Web", "Chrome 90+, Firefox 88+, Edge 90+, Safari 14+")

  Rel(director_plan, sgpta, "Accede vía", "HTTPS")
  Rel(analista, sgpta, "Accede vía", "HTTPS")
  Rel(consultor, sgpta, "Accede vía", "HTTPS")
  Rel(director_ti, sgpta, "Accede vía", "HTTPS")
  Rel(sgpta, smtp, "Envía emails", "SMTP/TLS :587")
```

---

## Nivel 2 — Contenedores

```mermaid
C4Container
  title SGPTA — Contenedores (docker-compose)

  Person(usuario, "Usuario", "Cualquier rol del sistema")

  Container(frontend, "Frontend", "React 18 + Vite + TypeScript + MUI v6", "SPA. Interfaz de usuario: formularios, tablas, dashboard, grafo interactivo, reportes.")
  Container(backend, "Backend", "Python 3.12 + Django 5 + DRF", "API REST. Toda la lógica de negocio: autenticación JWT, RBAC, 10 módulos, cron jobs, generación PDF/Excel, envío de emails.")
  ContainerDb(db, "Base de Datos", "PostgreSQL 16", "Persistencia de todos los datos. Full-text search con pg_trgm + tsvector. Migraciones versionadas.")

  System_Ext(smtp, "SMTP Server", "Correo institucional Universidad del Valle")

  Rel(usuario, frontend, "Usa", "HTTPS :3000")
  Rel(frontend, backend, "Llama API REST", "HTTP/JSON :8000/api/v1")
  Rel(backend, db, "Lee/Escribe", "PostgreSQL :5432")
  Rel(backend, smtp, "Envía emails", "SMTP/TLS :587")
```

---

## Nivel 3 — Componentes del Backend

```mermaid
C4Component
  title Backend SGPTA — Componentes (módulos Django)

  Container_Boundary(backend, "Backend — Django REST Framework") {

    Component(api_router, "API Router", "urls.py raíz", "Enruta /api/v1/* a cada módulo")
    Component(auth_mod, "auth", "ViewSet + Serializer + Permissions", "JWT login/logout, RBAC, perfil, recuperación contraseña")
    Component(process_mod, "process", "ViewSet + Serializer", "CRUD Eje, Proceso, Subproceso, Procedimiento, Documento. Validación integridad jerárquica.")
    Component(system_mod, "system", "ViewSet + Serializer + Signals", "Inventario sistemas TI, asociación N:M con procedimientos, métricas automáticas.")
    Component(person_mod, "person", "ViewSet + Serializer", "Directorio personas, asignación responsables a sistemas con roles.")
    Component(vendor_mod, "vendor", "ViewSet + Serializer", "Proveedores, contratos con histórico, alertas de vencimiento.")
    Component(analytics_mod, "analytics", "ViewSet (read-only)", "KPIs dashboard, agregaciones, métricas. Polling desde frontend cada 30s.")
    Component(graph_mod, "graph", "ViewSet (read-only)", "Serialización de nodos y enlaces para Cytoscape.js.")
    Component(search_mod, "search", "ViewSet (read-only)", "Full-text search con pg_trgm en todas las entidades.")
    Component(report_mod, "report", "ViewSet + Generadores", "Generación PDF (WeasyPrint) y Excel (openpyxl). Reportes programados con APScheduler.")
    Component(import_export_mod, "import_export", "ViewSet + Parsers", "Importación masiva Excel/CSV con validación. Exportación completa/selectiva.")
    Component(scheduler, "Scheduler", "APScheduler in-process", "Cron diario 6AM: alertas contratos. Cron 2AM: backup pg_dump. Reportes programados.")
  }

  ContainerDb(db, "PostgreSQL 16", "", "")
  Container_Ext(smtp, "SMTP", "", "")

  Rel(api_router, auth_mod, "")
  Rel(api_router, process_mod, "")
  Rel(api_router, system_mod, "")
  Rel(api_router, person_mod, "")
  Rel(api_router, vendor_mod, "")
  Rel(api_router, analytics_mod, "")
  Rel(api_router, graph_mod, "")
  Rel(api_router, search_mod, "")
  Rel(api_router, report_mod, "")
  Rel(api_router, import_export_mod, "")
  Rel(scheduler, vendor_mod, "Dispara alertas")
  Rel(scheduler, smtp, "Envía emails")
  Rel(auth_mod, db, "")
  Rel(process_mod, db, "")
  Rel(system_mod, db, "")
  Rel(person_mod, db, "")
  Rel(vendor_mod, db, "")
  Rel(analytics_mod, db, "")
  Rel(graph_mod, db, "")
  Rel(search_mod, db, "")
  Rel(report_mod, db, "")
  Rel(import_export_mod, db, "")
```

---

## Estructura de Módulos Django

```
backend/
├── config/                    # settings, urls raíz, wsgi/asgi
│   ├── settings/
│   │   ├── base.py
│   │   ├── development.py
│   │   └── production.py
│   └── urls.py
├── apps/
│   ├── auth/                  # autenticación, roles, JWT
│   ├── process/               # eje, proceso, subproceso, procedimiento, documento
│   ├── system/                # sistema, procedimiento_sistema
│   ├── person/                # persona, sistema_responsable
│   ├── vendor/                # proveedor, contrato
│   ├── analytics/             # vistas de KPIs y métricas
│   ├── graph/                 # serialización del grafo
│   ├── search/                # búsqueda full-text
│   ├── report/                # generación PDF y Excel
│   └── import_export/         # importación y exportación masiva
├── scheduler/                 # APScheduler jobs
├── core/                      # mixins, paginación, excepciones base
└── manage.py
```
