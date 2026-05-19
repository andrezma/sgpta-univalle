# Checklist de Revisión de Specs — SGPTA
Versión: 1.0 | Fecha: 2026-05-19

---

## ✅ Cobertura de Requisitos

| Módulo | RF cubiertos | US creadas | SP | Estado |
|--------|-------------|------------|----|--------|
| Autenticación y Usuarios | RF-01 a RF-08 | 6 US | 21 SP | ✅ Completo |
| Gestión de Procesos | RF-09 a RF-17 | 7 US | 34 SP | ✅ Completo |
| Sistemas Tecnológicos | RF-18 a RF-26 | 5 US | 34 SP | ✅ Completo |
| Gestión de Responsables | RF-27 a RF-37 | 4 US | 21 SP | ✅ Completo |
| Proveedores y Contratos | RF-38 a RF-46 | 5 US | 34 SP | ✅ Completo |
| Dashboard y Analítica | RF-47 a RF-55 | 5 US | 34 SP | ✅ Completo |
| Visualización Grafo | RF-56 a RF-64 | 4 US | 21 SP | ✅ Completo |
| Búsqueda y Filtros | RF-65 a RF-73 | 3 US | 13 SP | ✅ Completo |
| Reportes e Informes | RF-74 a RF-85 | 5 US | 34 SP | ✅ Completo |
| Importación / Exportación | RF-86 a RF-94 | 4 US | 21 SP | ✅ Completo |
| **TOTAL** | **94 RF** | **48 US** | **267 SP** | ✅ |

---

## 🔍 Ambigüedades Resueltas

| ID | Ambigüedad | Resolución | Impacto |
|----|-----------|------------|---------|
| A-01 | RF-25: ¿"Huérfano" aplica a sistemas con 0 procedimientos? | Sí — 0 ó 1 procedimientos = huérfano | US-03-03 |
| A-02 | RF-39: ¿Múltiples contratos activos por proveedor? | Solo 1 activo; los demás = HISTÓRICO o VENCIDO | US-05-02 |
| A-03 | RF-55: ¿"Tiempo real" implica WebSocket? | No — polling cada 30s desde frontend (sin ASGI) | ADR-0002 |
| A-04 | RF-81: ¿Formato JSON es visual o datos crudos? | Datos crudos con relaciones directas (para integraciones) | US-09-04 |
| A-05 | RF-25 vs RF-21: ¿Criticidad calculada vs manual son lo mismo? | Son independientes: `criticidad` (manual) + `es_critico_calculado` (≥10 proc.) | US-03-03, US-06-01 |

---

## ⚠️ Riesgos Técnicos Identificados y Mitigados

| Riesgo | Impacto | Mitigación | ADR |
|--------|---------|-----------|-----|
| Grafo con 500 nodos en cliente puede ser lento | Alto — RNF-03 | Cytoscape.js + lazy loading por eje + filtros por defecto | ADR-0002 |
| Full-text search en 20K procedimientos sin Elasticsearch | Medio — RNF-02 | GinIndex con pg_trgm en PostgreSQL — suficiente para la escala | ADR-0002 |
| Rate limiting no estaba en stack original | Alto — RNF-19 | DRF Throttling nativo + django-axes para bloqueo de IP | ADR-0002 |
| Reportes PDF en <10s (RNF-05) con WeasyPrint | Medio | Validar en Sprint 7 con dataset real; WeasyPrint es síncrono y rápido | — |
| APScheduler in-process puede perder jobs si el proceso muere | Bajo para MVP | Aceptable en MVP; migrar a Celery si la institución requiere HA | ADR-0002 |

---

## 📋 Checklist de Validación General

### Requisitos Funcionales
- [x] Todos los RF tienen al menos una US asociada
- [x] Todas las US tienen criterios de aceptación en Gherkin (mínimo 2)
- [x] Todas las US tienen Story Points asignados
- [x] Flujos de negocio críticos cubiertos (incidente 3AM, reporte Consejo Directivo, vencimiento contrato)
- [x] Reglas de negocio especiales documentadas en US (RF-26, RF-30, RF-31, RF-40)

### Requisitos No Funcionales
- [x] RNF-01 (Dashboard <3s): mitigado con polling 30s + índices PostgreSQL
- [x] RNF-02 (Búsqueda <2s): pg_trgm con GinIndex
- [x] RNF-03 (Grafo <5s / 500 nodos): Cytoscape.js + lazy loading
- [x] RNF-11 (2FA opcional): fuera de scope v1.0, documentado como backlog
- [x] RNF-12 (bcrypt): djangorestframework-simplejwt + Django password hashers
- [x] RNF-19 (Rate limiting): DRF Throttling + django-axes
- [x] RNF-24 (RBAC): DRF permission_classes + roles del modelo User
- [x] RNF-44/45 (Backups diarios, restauración <30min): APScheduler + pg_dump
- [x] RNF-56 (Tests >70%): incluido en DoD
- [x] RNF-60 (Migraciones versionadas): Django Migrations nativo
- [x] RNF-66 (Docker): docker-compose.yml generado
- [x] RNF-80 (LDAP/AD): opcional — fuera de scope v1.0

### Arquitectura y Stack
- [x] 3 servicios definidos: frontend, backend, db
- [x] docker-compose.yml con health checks y volúmenes
- [x] .env.example con todas las variables documentadas
- [x] ADRs generados: arquitectura, stack, UI/UX
- [x] Decisiones ambiguas del stack resueltas en ADR-0002 (grafo, rate limiting, búsqueda, contratos)

### Proceso
- [x] 10 Epics creadas en Taiga
- [x] 48 User Stories en Taiga con SP, Gherkin y Epic vinculada
- [x] 9 Sprints definidos (May 18 → Sep 18, 2026)
- [x] DoD y DoR documentados
- [x] Backlog priorizado por valor de negocio y dependencias técnicas

---

## 🚫 Fuera de Scope — v1.0

Los siguientes requisitos opcionales quedan explícitamente fuera del alcance de v1.0:

| RF/RNF | Descripción | Razón |
|--------|-------------|-------|
| RNF-11 | Autenticación de dos factores (2FA) | Opcional — agregar en v1.1 |
| RNF-80 | Integración LDAP / Active Directory | Opcional — requiere infraestructura universitaria |
| RF-85 (parcial) | Reportes programados con adjunto en email | Simplificar: v1.0 genera y almacena; v1.1 envía |
| — | Modo oscuro | No requerido en RNF; evaluar en v1.1 |
| — | Notificaciones push en navegador | No en alcance; evaluar con WebSocket en v2.0 |
