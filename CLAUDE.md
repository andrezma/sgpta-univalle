# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

---

## Project

**SGPTA** — Sistema de Gestión de Procesos y Arquitectura Tecnológica Universitaria  
Universidad del Valle | Django REST Framework + React 18 + PostgreSQL 16 | Docker Compose

3 services: `frontend` (React/Vite :3000) · `backend` (Django :8000) · `db` (PostgreSQL :5432)

---

## Common Commands

All development runs inside Docker. Never run backend commands directly on the host.

```bash
# Start full stack
docker compose up --build

# Backend: run all tests (coverage ≥70% enforced)
docker compose run --rm backend pytest

# Backend: run a single test file
docker compose run --rm backend pytest apps/system/tests/test_models.py

# Backend: run a single test by name
docker compose run --rm backend pytest apps/system/tests/test_models.py::TestSistema::test_critico_calculado

# Backend: lint and format
docker compose run --rm backend ruff check .
docker compose run --rm backend ruff format .

# Backend: create migration after changing a model
docker compose run --rm backend python manage.py makemigrations <app_name>
docker compose run --rm backend python manage.py migrate

# Backend: Django shell
docker compose run --rm backend python manage.py shell

# Frontend: install dependencies (inside container or locally)
cd frontend && npm install

# Frontend: lint
cd frontend && npm run lint

# Frontend: format
cd frontend && npm run format

# Frontend: tests
cd frontend && npm run test

# Pre-commit hooks (run against staged files)
pre-commit run --all-files
```

---

## Backend Architecture

### Settings

`config/settings/base.py` → `development.py` / `production.py` / `testing.py`

`DJANGO_SETTINGS_MODULE` defaults to `config.settings.development`. Tests use `config.settings.testing` (configured in `pyproject.toml`).

Config is read via `python-decouple` from `.env`. Copy `.env.example` → `.env` to start.

### Apps

10 apps under `backend/apps/`. The auth app is named `auth_app` (label `auth_app`) to avoid colliding with `django.contrib.auth`. Custom user model: `AUTH_USER_MODEL = "auth_app.Usuario"`.

| App | Responsibility |
|-----|---------------|
| `auth_app` | JWT auth, RBAC roles (ADMINISTRADOR / ANALISTA / CONSULTOR / DIRECTOR_TI) |
| `process` | Eje → Proceso → Subproceso → Procedimiento → Documento hierarchy |
| `system` | Sistema inventory, N:M with Procedimiento via `ProcedimientoSistema` |
| `person` | Persona directory, `SistemaResponsable` assignments |
| `vendor` | Proveedor, Contrato (one ACTIVO per vendor), AlertaContrato |
| `analytics` | Read-only KPI aggregations (polled every 30s from frontend) |
| `graph` | Cytoscape.js node/edge serialization |
| `search` | Cross-entity full-text search via pg_trgm |
| `report` | PDF (WeasyPrint) and Excel (openpyxl) generation |
| `import_export` | Bulk Excel/CSV import with row-level validation |

### RBAC

Permission classes live in `core/permissions.py`. Use them in ViewSets:
```python
from core.permissions import IsAdministradorOrAnalista
permission_classes = [IsAdministradorOrAnalista]
```

### Key Business Rules

- **RF-30** (`person/models.py`): `SistemaResponsable.clean()` enforces `persona XOR proveedor` — exactly one must be set.
- **RF-31** (`person/models.py`): `LIDER_FUNCIONAL` role requires a `persona`, never a `proveedor`.
- **RF-25** (`system/signals.py`): `Sistema.es_critico_calculado` is set automatically via `m2m_changed` signal when the procedure count crosses 10. The manual `criticidad` field is independent.
- **RF-40** (vendor serializer): Only 1 contract per vendor can have `estado=ACTIVO`. Validated in the serializer, not the model.

### Scheduled Jobs

`scheduler/setup.py` starts APScheduler in-process (called from `AppConfig.ready()` or entrypoint). Jobs:
- `check_contract_alerts` — 6:00 AM daily, creates `AlertaContrato` for contracts expiring ≤90 days
- `update_sistemas_criticos` — 6:10 AM daily, recalculates `es_critico_calculado`
- `backup_database` — 2:00 AM daily, `pg_dump` to `BACKUP_DIR`

### Pagination & Errors

All list endpoints use `core.pagination.StandardPagination` (page_size=20, max 200). Error shape is DRF default `{"detail": "..."}` for business errors, `{"field": ["msg"]}` for validation.

---

## Frontend Architecture

### State

- **Zustand** (`src/store/authStore.ts`): persists `accessToken`, `refreshToken`, `user` to localStorage. Single source of truth for auth.
- **React Query**: all server state. Default `staleTime: 30_000ms`. Analytics dashboard re-fetches every 30s.

### HTTP

`src/services/api.ts` — Axios instance with two interceptors:
1. **Request**: injects `Authorization: Bearer <token>` from Zustand store.
2. **Response**: on 401, queues concurrent requests, refreshes token via `/auth/token/refresh/`, then replays. On refresh failure, calls `logout()` and redirects to `/login`.

### RBAC

`src/features/auth/ProtectedRoute.tsx` guards routes by role. The `usePermissions()` hook (`src/hooks/usePermissions.ts`) exposes `canWrite`, `canAdmin`, `canManageTI`, `hasRole([...])`.

### Path aliases

`@/` maps to `src/` (configured in `vite.config.ts` and `tsconfig.app.json`).

### MUI Theme

`src/theme/theme.ts` — Universidad del Valle brand palette. Primary: `#95042d`. Do not override primary color inline; use theme tokens. The `codeStyle` export is for rendering `MP-XX-YY-ZZ` document codes in Roboto Mono.

---

## Data Model Key Relationships

```
Eje (tipo: ESTRATEGICO|MISIONAL|SOPORTE|CONTROL_EVALUACION)
  └─ Proceso (unique: codigo+eje)
       └─ Subproceso (unique: codigo+proceso)
            └─ Procedimiento (unique: orden+subproceso)
                 ├─ Documento  [M:N via ProcedimientoDocumento]
                 └─ Sistema    [M:N via ProcedimientoSistema (es_principal)]

Sistema
  ├─ proveedor FK → Proveedor (nullable)
  └─ responsables → SistemaResponsable (persona XOR proveedor)

Proveedor → Contrato (1 ACTIVO max) → AlertaContrato
```

All PKs are UUID v4. Deletions use `PROTECT` on all hierarchical foreign keys — validate before attempting deletion.

---

## API Base URL

`/api/v1/` — 10 module prefixes: `auth/`, `process/`, `systems/`, `persons/`, `vendors/`, `analytics/`, `graph/`, `search/`, `reports/`, `import-export/`

Full endpoint reference: `docs/design/api-design.md`

---

## Full-Text Search

`apps/search` uses `django.contrib.postgres` with `pg_trgm` GIN indexes. The extension must be enabled: `CREATE EXTENSION IF NOT EXISTS pg_trgm;`. Indexes are defined in `docs/design/database-schema.md` and should be added as a migration in `apps/search/migrations/`.

---

## Docs Reference

| Document | Purpose |
|----------|---------|
| `docs/design/database-schema.md` | Full ER diagram + all model definitions |
| `docs/design/api-design.md` | All endpoints, payloads, RBAC, throttling |
| `docs/design/component-map.md` | Full React component tree |
| `docs/design/architecture.md` | C4 diagrams (Context/Container/Component) |
| `docs/decisions-log.md` | All architectural decisions (DL-001 to DL-009) |
| `docs/process/definition-of-done.md` | DoD checklist for every PR |
