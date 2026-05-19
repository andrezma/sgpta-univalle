# Mapa de Componentes Frontend — SGPTA
React 18 + Vite + TypeScript + MUI v6 | 2026-05-19

---

## Árbol de Componentes

```
src/
├── main.tsx                          # Punto de entrada Vite
├── App.tsx                           # Router raíz + ThemeProvider + QueryClientProvider
├── theme/
│   └── theme.ts                      # MUI theme Universidad del Valle (#95042d)
├── routes/
│   └── index.tsx                     # React Router v6 — rutas protegidas por rol
│
├── layouts/
│   ├── MainLayout.tsx                # AppBar + Drawer + Outlet
│   ├── AuthLayout.tsx                # Centrado, fondo brand.pale
│   └── components/
│       ├── Navbar.tsx                # AppBar con logo Univalle + avatar + menú usuario
│       ├── Sidebar.tsx               # Drawer permanente con NavigationItems
│       └── NavigationItems.tsx       # Lista de links filtrados por rol
│
├── pages/
│   ├── auth/
│   │   ├── LoginPage.tsx             # Formulario login JWT
│   │   ├── PasswordResetPage.tsx     # Solicitud reset
│   │   └── PasswordResetConfirmPage.tsx
│   │
│   ├── dashboard/
│   │   └── DashboardPage.tsx         # KPIs + gráficos — polling 30s
│   │
│   ├── process/
│   │   ├── ProcessPage.tsx           # Lista ejes con árbol colapsable
│   │   ├── EjeDetailPage.tsx         # Detalle eje + lista procesos
│   │   ├── ProcesoDetailPage.tsx     # Detalle proceso + subprocesos
│   │   ├── SubprocesoDetailPage.tsx  # Detalle subproceso + procedimientos
│   │   └── DocumentoDetailPage.tsx   # Detalle documento
│   │
│   ├── systems/
│   │   ├── SystemsPage.tsx           # DataGrid sistemas con filtros
│   │   ├── SystemDetailPage.tsx      # Detalle sistema + tabs
│   │   └── SystemFormPage.tsx        # Crear / editar sistema
│   │
│   ├── persons/
│   │   ├── PersonsPage.tsx           # DataGrid personas
│   │   ├── PersonDetailPage.tsx      # Detalle persona + sistemas
│   │   └── PersonFormPage.tsx        # Crear / editar persona
│   │
│   ├── vendors/
│   │   ├── VendorsPage.tsx           # DataGrid proveedores
│   │   ├── VendorDetailPage.tsx      # Detalle proveedor + contratos
│   │   ├── VendorFormPage.tsx        # Crear / editar proveedor
│   │   ├── ContratoFormPage.tsx      # Crear / editar contrato
│   │   └── AlertasPage.tsx           # Alertas de vencimiento
│   │
│   ├── graph/
│   │   └── GraphPage.tsx             # Visualización Cytoscape.js
│   │
│   ├── search/
│   │   └── SearchPage.tsx            # Resultados búsqueda global
│   │
│   ├── reports/
│   │   ├── ReportsPage.tsx           # Lista reportes generados
│   │   └── ReportGeneratePage.tsx    # Formulario generar reporte
│   │
│   ├── import-export/
│   │   └── ImportExportPage.tsx      # Upload / descarga masiva
│   │
│   └── admin/
│       ├── UsersPage.tsx             # Solo ADMINISTRADOR
│       └── UserFormPage.tsx
│
├── features/                         # Lógica de negocio por dominio
│   ├── auth/
│   │   ├── authSlice.ts              # Zustand store: user, tokens, rol
│   │   ├── useAuth.ts                # Hook: login, logout, me
│   │   └── ProtectedRoute.tsx        # HOC verificación de rol
│   │
│   ├── dashboard/
│   │   ├── useDashboard.ts           # React Query — refetch 30s
│   │   ├── KpiCard.tsx               # Card métrica (número grande + label)
│   │   ├── SistemasChart.tsx         # Recharts — PieChart tipo/estado
│   │   ├── CriticidadChart.tsx       # Recharts — BarChart criticidad
│   │   └── AlertasBanner.tsx         # MUI Alert — contratos por vencer
│   │
│   ├── process/
│   │   ├── useProcess.ts             # React Query CRUD ejes/procesos/etc.
│   │   ├── ProcessTree.tsx           # MUI TreeView (árbol Eje→Proceso→Sub)
│   │   ├── EjeCard.tsx               # Card resumen eje
│   │   ├── ProcesoForm.tsx           # react-hook-form + Zod
│   │   ├── SubprocesoForm.tsx
│   │   ├── ProcedimientoForm.tsx
│   │   └── DocumentoForm.tsx
│   │
│   ├── systems/
│   │   ├── useSystem.ts              # React Query CRUD sistemas
│   │   ├── SystemTable.tsx           # MUI X DataGrid con filtros avanzados
│   │   ├── SystemCard.tsx            # Card resumen sistema (usado en detalle de proceso)
│   │   ├── SystemForm.tsx            # react-hook-form + Zod — 10+ campos
│   │   ├── SystemDetailTabs.tsx      # Tabs: Info | Procedimientos | Responsables | Contratos
│   │   ├── ProcedimientoSistemaTable.tsx  # Sub-tabla de asociaciones
│   │   └── CriticidadBadge.tsx       # Chip coloreado por criticidad
│   │
│   ├── persons/
│   │   ├── usePerson.ts
│   │   ├── PersonTable.tsx           # MUI X DataGrid
│   │   ├── PersonForm.tsx            # Con ImageField para foto
│   │   ├── ResponsableForm.tsx       # Selección persona XOR proveedor + rol
│   │   └── ResponsableChip.tsx       # Chip con avatar + rol
│   │
│   ├── vendors/
│   │   ├── useVendor.ts
│   │   ├── VendorTable.tsx           # MUI X DataGrid
│   │   ├── VendorForm.tsx
│   │   ├── ContratoTimeline.tsx      # MUI Timeline — historial contratos
│   │   ├── ContratoForm.tsx          # Con DatePicker MUI X
│   │   ├── AlertaChip.tsx            # Chip: ALTA=rojo, MEDIA=naranja, BAJA=amarillo
│   │   └── ContratoStatusBadge.tsx
│   │
│   ├── graph/
│   │   ├── useGraph.ts               # React Query — carga nodos+aristas
│   │   ├── GraphCanvas.tsx           # Cytoscape.js con react-cytoscapejs
│   │   ├── GraphControls.tsx         # Filtros eje, zoom, layout selector
│   │   ├── GraphLegend.tsx           # Leyenda tipos de nodo
│   │   └── NodeTooltip.tsx           # Tooltip al hacer hover en nodo
│   │
│   ├── search/
│   │   ├── useSearch.ts              # React Query — debounce 300ms
│   │   ├── GlobalSearchBar.tsx       # TextField en Navbar con autocomplete
│   │   ├── SearchResults.tsx         # Lista agrupada por tipo
│   │   └── SearchResultItem.tsx      # Item con icon tipo + highlight
│   │
│   ├── reports/
│   │   ├── useReports.ts
│   │   ├── ReportTable.tsx           # DataGrid con estado (GENERANDO / LISTO)
│   │   ├── ReportForm.tsx            # Selector tipo + formato + filtros
│   │   └── ReportStatusChip.tsx
│   │
│   └── import-export/
│       ├── useImportExport.ts
│       ├── FileUploadZone.tsx        # Drag & drop con react-dropzone
│       ├── ValidationResults.tsx     # Tabla errores por fila/campo
│       └── ExportOptionsForm.tsx
│
├── components/                        # Componentes UI reutilizables
│   ├── common/
│   │   ├── PageHeader.tsx            # Título + breadcrumb + acciones
│   │   ├── ConfirmDialog.tsx         # MUI Dialog para confirmar borrados
│   │   ├── EmptyState.tsx            # Ilustración + CTA cuando no hay datos
│   │   ├── LoadingOverlay.tsx        # CircularProgress centrado
│   │   ├── ErrorBoundary.tsx         # React Error Boundary con fallback MUI
│   │   └── CopyableCode.tsx          # Código MP-XX-YY-ZZ con botón copiar
│   │
│   ├── forms/
│   │   ├── RHFTextField.tsx          # Controller wrapper MUI TextField
│   │   ├── RHFSelect.tsx             # Controller wrapper MUI Select
│   │   ├── RHFDatePicker.tsx         # Controller wrapper MUI X DatePicker
│   │   ├── RHFSwitch.tsx             # Controller wrapper MUI Switch
│   │   ├── RHFAutocomplete.tsx       # Controller wrapper MUI Autocomplete + buscar API
│   │   └── FormActions.tsx           # Botones Guardar / Cancelar
│   │
│   └── data/
│       ├── StatusChip.tsx            # Chip genérico con mapeo estado→color
│       ├── RolBadge.tsx              # Chip rol usuario
│       └── DateDisplay.tsx           # Formateador de fechas (date-fns)
│
├── hooks/
│   ├── usePermissions.ts             # RBAC: canCreate(entity), canEdit, canDelete
│   ├── useDebounce.ts                # Debounce genérico para search
│   ├── usePagination.ts              # Estado paginación MUI X compatible
│   └── useNotification.ts            # Snackbar global (éxito / error / info)
│
├── services/
│   ├── api.ts                        # Instancia Axios con interceptores JWT
│   ├── auth.service.ts
│   ├── process.service.ts
│   ├── system.service.ts
│   ├── person.service.ts
│   ├── vendor.service.ts
│   ├── analytics.service.ts
│   ├── graph.service.ts
│   ├── search.service.ts
│   ├── report.service.ts
│   └── import-export.service.ts
│
├── store/
│   └── authStore.ts                  # Zustand — user, tokens, rol, hydrate from localStorage
│
├── types/
│   ├── auth.types.ts
│   ├── process.types.ts
│   ├── system.types.ts
│   ├── person.types.ts
│   ├── vendor.types.ts
│   ├── analytics.types.ts
│   ├── graph.types.ts
│   └── api.types.ts                  # PaginatedResponse<T>, ApiError
│
└── utils/
    ├── permissions.ts                # Mapa rol → permisos por entidad
    ├── formatters.ts                 # Moneda COP, fechas, siglas
    └── validators.ts                 # Schemas Zod reutilizables
```

---

## Componentes Clave — Detalle

### `features/dashboard/DashboardPage.tsx`
```
┌─────────────────────────────────────────────────────────┐
│  KpiCard  KpiCard  KpiCard  KpiCard  KpiCard  KpiCard   │  (Grid 2xs=12 sm=6 md=4 lg=2)
├─────────────────────────────────────────────────────────┤
│  SistemasChart (PieChart)  │  CriticidadChart (BarChart) │  (Grid md=6)
├─────────────────────────────────────────────────────────┤
│  AlertasBanner (si contratos_proximos_vencer > 0)       │
└─────────────────────────────────────────────────────────┘
```

### `features/systems/SystemDetailTabs.tsx`
```
Tab: Información General
  → campos del sistema, CriticidadBadge, proveedor link

Tab: Procedimientos asociados
  → ProcedimientoSistemaTable (DataGrid mini, es_principal badge)
  → Botón "Asociar procedimiento" (solo ADMINISTRADOR/DIRECTOR_TI)

Tab: Responsables
  → Lista ResponsableChip con avatar + rol
  → Botón "Agregar responsable"

Tab: Contratos (visible si tiene proveedor)
  → ContratoTimeline (últimos 5 contratos)
```

### `features/graph/GraphCanvas.tsx`
```
Controles:
  - Select "Filtrar por Eje" → llama GET /graph/?eje=<uuid>
  - Select "Layout" (cose-bilkent | grid | circle | breadthfirst)
  - Botones: Zoom In | Zoom Out | Fit | Captura PNG

Cytoscape config:
  - Nodos: eje (hexágono #95042d) | proceso (círculo gris) |
            subproceso (círculo claro) | sistema (cuadrado con color por criticidad)
  - Aristas: animación hover, tooltip con tipo de relación
  - Lazy loading: carga por eje al seleccionar en el filtro
```

### `services/api.ts`
```typescript
const api = axios.create({ baseURL: import.meta.env.VITE_API_URL + '/api/v1' });

// Interceptor request: adjunta Bearer token
api.interceptors.request.use(config => {
  const token = authStore.getState().accessToken;
  if (token) config.headers.Authorization = `Bearer ${token}`;
  return config;
});

// Interceptor response: refresca token en 401
api.interceptors.response.use(
  res => res,
  async err => {
    if (err.response?.status === 401 && !err.config._retry) {
      err.config._retry = true;
      await authStore.getState().refreshToken();
      return api(err.config);
    }
    return Promise.reject(err);
  }
);
```

---

## Rutas y RBAC

```typescript
// routes/index.tsx — esquema simplificado
const routes = [
  { path: '/login',         element: <LoginPage />,          public: true },
  { path: '/',              element: <DashboardPage />,       roles: ALL },
  { path: '/procesos/*',    element: <ProcessPage />,         roles: ALL },
  { path: '/sistemas/*',    element: <SystemsPage />,         roles: ALL },
  { path: '/personas/*',    element: <PersonsPage />,         roles: ['ADMINISTRADOR','DIRECTOR_TI','ANALISTA'] },
  { path: '/proveedores/*', element: <VendorsPage />,         roles: ['ADMINISTRADOR','DIRECTOR_TI'] },
  { path: '/grafo',         element: <GraphPage />,           roles: ALL },
  { path: '/busqueda',      element: <SearchPage />,          roles: ALL },
  { path: '/reportes/*',    element: <ReportsPage />,         roles: ALL },
  { path: '/importacion',   element: <ImportExportPage />,    roles: ['ADMINISTRADOR','ANALISTA'] },
  { path: '/admin/*',       element: <UsersPage />,           roles: ['ADMINISTRADOR'] },
];
```

---

## Dependencias Frontend

```json
{
  "dependencies": {
    "react": "^18.3.0",
    "react-dom": "^18.3.0",
    "react-router-dom": "^6.23.0",
    "@mui/material": "^6.0.0",
    "@mui/x-data-grid": "^7.0.0",
    "@mui/x-date-pickers": "^7.0.0",
    "@mui/icons-material": "^6.0.0",
    "@emotion/react": "^11.11.0",
    "@emotion/styled": "^11.11.0",
    "axios": "^1.7.0",
    "@tanstack/react-query": "^5.40.0",
    "zustand": "^4.5.0",
    "react-hook-form": "^7.51.0",
    "zod": "^3.23.0",
    "@hookform/resolvers": "^3.6.0",
    "cytoscape": "^3.29.0",
    "react-cytoscapejs": "^2.0.0",
    "cytoscape-cose-bilkent": "^4.1.0",
    "recharts": "^2.12.0",
    "react-dropzone": "^14.2.0",
    "date-fns": "^3.6.0"
  },
  "devDependencies": {
    "vite": "^5.3.0",
    "typescript": "^5.5.0",
    "@vitejs/plugin-react": "^4.3.0",
    "@storybook/react-vite": "^8.0.0",
    "vitest": "^1.6.0",
    "@testing-library/react": "^16.0.0",
    "playwright": "^1.45.0",
    "eslint": "^9.0.0"
  }
}
```
