# Decisions Log — SGPTA
**Sistema de Gestión de Procesos y Arquitectura Tecnológica Universitaria**
Universidad del Valle

---

## DL-001 — Entorno de Desarrollo
- **Decisión:** Docker + Docker Compose como entorno único de desarrollo
- **Fecha:** 14-May-2026
- **Estado:** ✅ Aprobado
- **Contexto:** Garantiza paridad entre entornos de todos los desarrolladores y facilita onboarding
- **Consecuencias:** Todo el equipo necesita Docker instalado. Hot-reload vía volúmenes.

## DL-002 — Metodología de Desarrollo
- **Decisión:** Scrum con sprints de 2 semanas
- **Fecha:** 14-May-2026
- **Estado:** ✅ Aprobado
- **Contexto:** Permite ajuste iterativo de requisitos con stakeholders universitarios
- **Consecuencias:** Ceremonias definidas, story points en Fibonacci, criterios Gherkin

## DL-003 — Herramienta de Gestión
- **Decisión:** Taiga.io como herramienta de gestión de proyectos
- **Fecha:** 14-May-2026
- **Estado:** ✅ Aprobado
- **Contexto:** Open source, jerarquía Epic→Story→Task, Scrum nativo

---

## DL-004 — Arquitectura del Sistema
- **Decisión:** 3 servicios — Frontend + Backend (API REST) + PostgreSQL
- **Fecha:** 2026-05-15
- **Estado:** ✅ Aprobado
- **Servicios:** frontend:3000, backend:8000, db:5432
- **ADR:** `docs/adr/ADR-0001-arquitectura.md`

## DL-005 — Stack Tecnológico
- **Backend:** Python 3.12 + Django 5.x + Django REST Framework 3.15
- **Frontend:** React 18 + Vite 5 + TypeScript
- **ORM:** Django ORM (nativo) + Django Migrations
- **BD:** PostgreSQL 16
- **Tareas programadas:** APScheduler (in-process, sin broker adicional)
- **Full-text search:** django.contrib.postgres (pg_trgm nativo)
- **Fecha:** 2026-05-15 | **ADR:** `docs/adr/ADR-0002-stack.md`

## DL-006 — UI/UX y Design System
- **Component library:** MUI v6 + MUI X (DataGrid, DatePickers)
- **Estrategia:** Code-first con Storybook 8
- **Iconos:** @mui/icons-material
- **Tipografía:** Roboto + system-ui stack (distingue I/l/1)
- **Paleta primaria:** Marca institucional Universidad del Valle (#95042d)
- **Grafo:** Cytoscape.js | **Gráficos:** Recharts
- **Fecha:** 2026-05-15 | **ADR:** `docs/adr/ADR-0003-uiux.md`

## DL-007 — Decisiones Técnicas Resueltas en Etapa 3 (Revisión)
- **Librería grafo:** Cytoscape.js + react-cytoscapejs (lazy loading por eje)
- **Rate limiting:** DRF Throttling nativo + django-axes para bloqueo de login
- **Full-text search:** django.contrib.postgres + pg_trgm con GinIndex (suficiente para 20K registros)
- **Contratos por proveedor:** N:M — solo 1 activo simultáneo por proveedor
- **Criticidad:** dos campos independientes — manual (RF-21) y calculado (RF-25, ≥10 procedimientos)
- **Dashboard "tiempo real":** polling 30s desde frontend (sin WebSocket ni ASGI)
- **Exportación JSON:** datos crudos con relaciones, no visual
- **Fuera de scope v1.0:** 2FA, LDAP/AD, modo oscuro, notificaciones push
- **Fecha:** 2026-05-19 | **Docs:** `docs/specs/review-checklist.md`

## DL-008 — Diseño de API REST (Etapa 4)
- **Decisión:** 10 módulos DRF con prefijos `/api/v1/{módulo}/`
- **Autenticación:** JWT Bearer (djangorestframework-simplejwt) — access 30min, refresh 1 día
- **Paginación:** cursor/page global, `page_size=20` por defecto
- **Throttling:** anón 100/día, autenticado 1000/hora, login 10/min
- **RBAC por endpoint:** documentado en `docs/design/api-design.md`
- **Fecha:** 2026-05-19

## DL-009 — Arquitectura de Componentes Frontend (Etapa 4)
- **Estructura:** pages/ + features/ (lógica por dominio) + components/ (UI reutilizable)
- **State management:** Zustand (auth global) + React Query (server state)
- **Formularios:** react-hook-form + Zod (validación client-side espeja validación DRF)
- **Routing con RBAC:** ProtectedRoute HOC con verificación de rol
- **Fecha:** 2026-05-19 | **Docs:** `docs/design/component-map.md`

## Decisiones Pendientes (Etapa 4 cerrada — Pendientes Etapa 5+)
- [ ] Plataforma de despliegue (cloud vs on-premise universitario)
- [ ] Estrategia de branching (GitFlow vs Trunk-based)
- [ ] Integración LDAP/Active Directory (opcional según RNF-80 — v1.1)
