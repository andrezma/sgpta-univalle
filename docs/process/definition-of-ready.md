# Definition of Ready (DoR) — SGPTA
**Universidad del Valle | Stack: Django REST Framework + React + Vite + PostgreSQL**
Versión: 1.0 | Fecha: 2026-05-19

---

Una User Story está **READY** para entrar al Sprint cuando cumple **todos** los criterios:

---

## Criterios Obligatorios

- [ ] **Título** en formato `US-XX-YY: Verbo + sustantivo` (ej: `US-03-01: Registro y edición de sistemas TI`)
- [ ] **Descripción** completa en formato:
  ```
  Como [rol],
  Quiero [acción],
  Para [beneficio de negocio].
  ```
- [ ] **Criterios de aceptación** escritos en Gherkin (mínimo 2):
  ```gherkin
  DADO [contexto]
  CUANDO [acción]
  ENTONCES [resultado esperado]
  ```
- [ ] **Story Points** estimados en escala Fibonacci (1, 2, 3, 5, 8, 13)
- [ ] **Epic** asignada en Taiga
- [ ] **Sprint** asignado en Taiga

## Criterios Técnicos

- [ ] Los modelos de Django afectados están identificados (o se especifica que requieren modelos nuevos)
- [ ] Los endpoints de la API REST están esbozados (método HTTP + ruta, ej: `GET /api/v1/systems/`)
- [ ] Las reglas de negocio especiales están documentadas en la descripción (ej: "Sistema SaaS debe tener proveedor")
- [ ] Las dependencias con otras US están identificadas y esas US están en estado Done o en el mismo Sprint
- [ ] Los permisos RBAC requeridos están especificados (¿qué roles pueden ejecutar esta acción?)

## Criterios de UX

- [ ] Si la US introduce una pantalla nueva: los componentes MUI necesarios están identificados
- [ ] Si la US incluye un formulario complejo (>5 campos): los campos y validaciones están listados
- [ ] Si la US incluye visualizaciones (gráficos, grafo, árbol): el tipo de visualización está definido

## Criterios de Calidad

- [ ] No hay ambigüedades en los criterios de aceptación (todo el equipo interpreta igual)
- [ ] El equipo puede completar la US dentro de un Sprint de 2 semanas
  - Si supera 8 SP: considerar dividir en dos US
- [ ] No hay bloqueos técnicos conocidos (dependencias externas, acceso a datos, permisos)

---

## Checklist Rápido para Refinement

Durante el Backlog Refinement, el Product Owner valida:

| Pregunta | Esperado |
|----------|----------|
| ¿Todos entienden qué hay que hacer? | Sí, sin dudas mayores |
| ¿Está acotada a un sprint? | ≤ 8 SP o dividida |
| ¿Tiene criterios de aceptación testables? | Mínimo 2 escenarios Gherkin |
| ¿Las dependencias están resueltas? | Sí o en el mismo sprint |
| ¿El equipo puede empezar mañana? | Sin bloqueos conocidos |

---

> **Nota:** Una US que no cumple el DoR **no puede entrar al Sprint**. El Analista o PO es responsable de completarla antes del Sprint Planning.
