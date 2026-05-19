# ADR-0003 — UI/UX y Design System

| Campo       | Valor         |
|-------------|---------------|
| Estado      | ✅ Aprobado    |
| Fecha       | 2026-05-15    |

---

## Decisión

| Elemento          | Elección                                      |
|-------------------|-----------------------------------------------|
| Component library | MUI (Material UI) v6                          |
| Estrategia diseño | Code-first con Storybook 8                    |
| Iconos            | @mui/icons-material (Material Icons)          |
| Tipografía        | Roboto + system-ui fallback stack             |
| Paleta primaria   | Marca institucional Universidad del Valle     |

---

## Paleta de Colores

### Marca Institucional
| Token        | Hex       | Contraste /blanco | Uso permitido                          |
|--------------|-----------|-------------------|----------------------------------------|
| `--marca`        | `#95042d` | 9.00:1 AAA ✅  | Primary: botones, links, headers       |
| `--marca-claro`  | `#c4627a` | 3.91:1 ⚠️    | Solo íconos y texto grande (≥18px bold)|
| `--marca-oscuro` | `#6b0020` | 12.76:1 AAA ✅ | Hover, pressed states                  |
| `--marca-web`    | `#b5003a` | 6.94:1 AA ✅   | Links, estados focus                   |
| `--marca-pálido` | `#fdf0f3` | 1.11:1 ❌     | Solo fondo (highlight, chips, badges)  |

### Colores Complementarios (generados para el sistema)
| Token           | Hex       | Uso                                    |
|-----------------|-----------|----------------------------------------|
| Secondary       | `#455a64` | Acciones secundarias, navbar           |
| Success         | `#2e7d32` | Contratos activos, estados OK          |
| Warning         | `#e65100` | Alertas vencimiento 60 días            |
| Error           | `#c62828` | Alertas vencimiento 30 días, errores   |
| Info            | `#01579b` | Información, tooltips                  |
| Background      | `#f5f5f5` | Fondo de página                        |
| Surface         | `#ffffff` | Fondo de cards y formularios           |

---

## Tipografía

| Elemento      | Fuente                                              | Peso  | Tamaño |
|---------------|-----------------------------------------------------|-------|--------|
| Base stack    | `'Roboto', 'Segoe UI', system-ui, -apple-system`   | —     | —      |
| h1            | Roboto                                              | 700   | 2.5rem |
| h2            | Roboto                                              | 600   | 2rem   |
| h3            | Roboto                                              | 600   | 1.5rem |
| h4            | Roboto                                              | 500   | 1.25rem|
| body1         | Roboto                                              | 400   | 1rem   |
| body2         | Roboto                                              | 400   | 0.875rem|
| código/IDs    | `'Roboto Mono', 'Courier New', monospace`           | 400   | 0.875rem|

> **Regla:** Roboto distingue visualmente I, l y 1 — cumple el requisito de legibilidad para códigos MP-XX-YY-ZZ y NITs.

---

## Estrategia Code-first + Storybook 8

- Cada componente se desarrolla con su historia en Storybook antes de integrarse
- Catálogo de componentes vivo como documentación técnica
- Estados cubiertos: default, hover, active, disabled, loading, error
- Componentes personalizados sobre MUI: `SgptaDataGrid`, `ProcessTree`, `SystemGraph`

---

## Librerías UI Clave

| Propósito           | Librería                    | Justificación                     |
|---------------------|-----------------------------|-----------------------------------|
| Componentes base    | `@mui/material` v6          | Design system completo             |
| Tablas avanzadas    | `@mui/x-data-grid`          | RF-80: listados filtrables         |
| Date pickers        | `@mui/x-date-pickers`       | RF-39: vigencia contratos          |
| Iconos              | `@mui/icons-material`       | Nativo MUI, 2000+ íconos           |
| Grafo interactivo   | `cytoscape` + `react-cytoscapejs` | RF-56-64: hasta 500 nodos    |
| Gráficos dashboard  | `recharts`                  | RF-48-50: barras, torta, líneas    |
| Formularios         | `react-hook-form` + `zod`   | Validación type-safe               |
| Exportar grafo      | `html-to-image`             | RF-64: PNG/SVG del grafo           |
| Storybook           | `@storybook/react` v8       | Estrategia code-first              |
