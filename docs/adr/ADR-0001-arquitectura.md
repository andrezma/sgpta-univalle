# ADR-0001 — Arquitectura del Sistema

| Campo       | Valor                              |
|-------------|------------------------------------|
| Estado      | ✅ Aprobado                         |
| Fecha       | 2026-05-15                         |
| Decidido por| Director de Planeación / Equipo TI |

---

## Contexto

El SGPTA requiere soportar 10 módulos funcionales para ~100 usuarios concurrentes en ambiente universitario. El equipo técnico es pequeño y el despliegue objetivo es un servidor institucional con Docker.

## Decisión

**Arquitectura de 3 Servicios** con separación clara de responsabilidades:

```
┌──────────────┐   REST/HTTP   ┌──────────────┐    SQL     ┌──────────────┐
│   FRONTEND   │ ◄───────────► │   BACKEND    │ ◄────────► │  POSTGRESQL  │
│   :3000      │               │   :8000      │            │   :5432      │
└──────────────┘               └──────────────┘            └──────────────┘
```

| Servicio      | Responsabilidad                                         | Puerto |
|---------------|---------------------------------------------------------|--------|
| `frontend`    | Interfaz web, grafo interactivo, gráficos, formularios  | 3000   |
| `backend`     | API REST, lógica de negocio, 10 módulos, cron jobs, email | 8000 |
| `db`          | PostgreSQL, migraciones, full-text search nativo        | 5432   |

## Decisiones Técnicas Derivadas

- **Grafo interactivo (RF-56-64):** renderizado 100% en cliente (D3.js / Cytoscape.js)
- **Full-text search (RF-65-73):** PostgreSQL `pg_trgm` + `tsvector`, sin Elasticsearch
- **Alertas y backups (RF-43, RF-94):** cron jobs dentro del Backend
- **Envío de emails (RF-44):** cliente SMTP dentro del Backend, sin servicio separado
- **Generación PDF/Excel (RF-74-85):** librerías del Backend, archivos en volumen Docker
- **Caché:** caché en memoria del proceso Backend para MVP; Redis evaluable en futuro

## Consecuencias Positivas
- `docker compose up` levanta todo el entorno con 3 contenedores
- Menor complejidad operacional para el equipo universitario
- Un único repositorio y pipeline CI/CD más simple
- Onboarding rápido de nuevos desarrolladores

## Consecuencias a Gestionar
- El Backend concentra toda la lógica: disciplina interna de módulos obligatoria
- Escalar requiere escalar todo el Backend (aceptable para 100 usuarios concurrentes)
- Sin caché distribuida: compensar con índices PostgreSQL bien diseñados

## Alternativas Descartadas
- **Microservicios (12 servicios):** descartado por exceso de complejidad operacional
- **5 servicios (+ Redis + Nginx):** descartado por preferencia de simplicidad en MVP
