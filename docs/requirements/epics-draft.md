# Epics — SGPTA (Taiga-Ready)
**Sistema de Gestión de Procesos y Arquitectura Tecnológica Universitaria**
Universidad del Valle | Versión: 1.0 | 14-May-2026

---

## Instrucciones para Taiga
Crear cada bloque como un Epic en Taiga con las etiquetas indicadas.
Las User Stories se crearán en la Etapa 3 (Revisión y Validación) una vez validadas las Epics.

---

## EPIC-01 — Autenticación y Gestión de Usuarios

**Título:** Autenticación y Gestión de Usuarios
**Color sugerido:** 🔵 Azul
**Etiquetas:** `auth`, `seguridad`, `usuarios`, `sprint-1`
**Story Points estimados (total Epic):** 21

**Descripción:**
Como sistema institucional que maneja datos sensibles de la universidad, necesita un módulo de autenticación robusto con control de acceso basado en roles (RBAC) que garantice que cada usuario solo vea y modifique lo que le corresponde según su función.

**Requisitos cubiertos:** RF-01 a RF-08, RNF-11 a RNF-27 (seguridad)

**User Stories candidatas (a detallar en Etapa 3):**
- US-01-01: Registro e inicio de sesión
- US-01-02: Gestión de roles y permisos (RBAC)
- US-01-03: Gestión de perfil y seguridad de cuenta
- US-01-04: Cierre de sesión y expiración automática

**Criterio de aceptación clave (Gherkin):**
```gherkin
DADO que un Consultor inicia sesión en el sistema
CUANDO intenta acceder a la funcionalidad de creación de procesos
ENTONCES el sistema deniega la acción y muestra mensaje: "No tiene permisos para esta operación"
```

---

## EPIC-02 — Gestión de Procesos Organizacionales

**Título:** Gestión de Procesos Organizacionales
**Color sugerido:** 🟢 Verde
**Etiquetas:** `procesos`, `jerarquía`, `crud`, `núcleo`
**Story Points estimados (total Epic):** 34

**Descripción:**
Como analista de procesos, necesito documentar y mantener la jerarquía completa de la organización (Eje → Proceso → Subproceso → Procedimiento → Documento) de forma estructurada, validada y navegable, para que cualquier usuario pueda entender cómo opera la universidad.

**Requisitos cubiertos:** RF-09 a RF-17

**User Stories candidatas:**
- US-02-01: CRUD de Ejes organizacionales
- US-02-02: CRUD de Procesos con validación de código único
- US-02-03: CRUD de Subprocesos vinculados a proceso padre
- US-02-04: CRUD de Procedimientos y Documentos
- US-02-05: Vista árbol jerárquica navegable
- US-02-06: Validación de integridad referencial (no eliminar padres con hijos)

**Criterio de aceptación clave (Gherkin):**
```gherkin
DADO que existe el Proceso "Gestión Académica" con 3 Subprocesos activos
CUANDO el Analista intenta eliminar el Proceso "Gestión Académica"
ENTONCES el sistema bloquea la eliminación
  Y muestra: "No se puede eliminar: existen 3 subprocesos asociados"
  Y sugiere: "Elimine primero los elementos dependientes"
```

---

## EPIC-03 — Gestión de Sistemas Tecnológicos

**Título:** Gestión de Sistemas Tecnológicos
**Color sugerido:** 🟣 Morado
**Etiquetas:** `sistemas`, `tecnología`, `inventario`, `núcleo`
**Story Points estimados (total Epic):** 34

**Descripción:**
Como Director de TI, necesito mantener el inventario completo de sistemas tecnológicos de la universidad, sus características técnicas, relaciones con procedimientos y métricas de uso, para tomar decisiones informadas sobre inversión, reemplazo y criticidad tecnológica.

**Requisitos cubiertos:** RF-18 a RF-26

**User Stories candidatas:**
- US-03-01: CRUD de Sistemas con atributos completos
- US-03-02: Asociación N:M Sistema ↔ Procedimiento
- US-03-03: Cálculo automático de métricas (huérfano, crítico)
- US-03-04: Validación de reglas de negocio (proveedor para Comercial/SaaS)

**Criterio de aceptación clave (Gherkin):**
```gherkin
DADO que el Analista registra un nuevo sistema con tipo "SaaS"
CUANDO intenta guardarlo sin asignar un proveedor
ENTONCES el sistema muestra error de validación: "Los sistemas SaaS deben tener un proveedor asignado"
  Y el formulario no se envía hasta corregir el campo
```

---

## EPIC-04 — Gestión de Responsables

**Título:** Gestión de Responsables (Personas)
**Color sugerido:** 🟡 Amarillo
**Etiquetas:** `responsables`, `personas`, `directorio`, `rrhh`
**Story Points estimados (total Epic):** 21

**Descripción:**
Como sistema de gestión institucional, necesito mantener un directorio actualizado de las personas responsables de cada sistema tecnológico, con sus roles y datos de contacto, para que en cualquier incidente se pueda escalar de forma inmediata al contacto correcto.

**Requisitos cubiertos:** RF-27 a RF-37

**User Stories candidatas:**
- US-04-01: CRUD de Personas con datos de contacto
- US-04-02: Asignación de responsables a sistemas con roles
- US-04-03: Directorio de contactos exportable
- US-04-04: Visualización de carga de trabajo por persona

**Criterio de aceptación clave (Gherkin):**
```gherkin
DADO que el Director TI asigna un Proveedor como "Líder Funcional" de un sistema
CUANDO confirma la asignación
ENTONCES el sistema rechaza con: "El Líder Funcional debe ser siempre una persona interna"
  Y mantiene el campo vacío para corrección
```

---

## EPIC-05 — Gestión de Proveedores y Contratos

**Título:** Gestión de Proveedores y Contratos
**Color sugerido:** 🟠 Naranja
**Etiquetas:** `proveedores`, `contratos`, `alertas`, `financiero`
**Story Points estimados (total Epic):** 34

**Descripción:**
Como Director de TI, necesito gestionar la información de proveedores tecnológicos y sus contratos vigentes, con alertas automáticas de vencimiento, para evitar discontinuidades de servicio y negociar renovaciones con anticipación suficiente.

**Requisitos cubiertos:** RF-38 a RF-46

**User Stories candidatas:**
- US-05-01: CRUD de Proveedores con NIT único
- US-05-02: Gestión de información contractual con histórico
- US-05-03: Alertas automáticas de vencimiento (30/60/90 días)
- US-05-04: Notificaciones por email a Director TI y responsables
- US-05-05: Dashboard financiero de contratos (monto total, por vencer)

**Criterio de aceptación clave (Gherkin):**
```gherkin
DADO que el contrato del proveedor "FinSys S.A." vence en 58 días
CUANDO el sistema ejecuta la tarea diaria de monitoreo a las 6:00 AM
ENTONCES genera alerta de tipo MEDIA
  Y envía email automático al Director TI con: nombre proveedor, sistema afectado, fecha vencimiento, monto
  Y el link del email lleva directamente al detalle del proveedor
```

---

## EPIC-06 — Dashboard y Analítica

**Título:** Dashboard y Analítica Institucional
**Color sugerido:** 🔴 Rojo
**Etiquetas:** `dashboard`, `kpi`, `analítica`, `dirección`
**Story Points estimados (total Epic):** 34

**Descripción:**
Como Director de Planeación, necesito un dashboard ejecutivo con KPIs en tiempo real que me muestre el estado de la transformación digital universitaria, cobertura de sistematización por eje/proceso y alertas críticas, para presentar información precisa al Consejo Directivo en cualquier momento.

**Requisitos cubiertos:** RF-47 a RF-55

**User Stories candidatas:**
- US-06-01: Panel de KPIs en tiempo real
- US-06-02: Gráficos de distribución y cobertura
- US-06-03: Listas de sistemas críticos y huérfanos
- US-06-04: Filtros del dashboard por eje/fecha/estado

**Criterio de aceptación clave (Gherkin):**
```gherkin
DADO que el Director accede al Dashboard
CUANDO selecciona el filtro "Eje: Control y Evaluación"
ENTONCES el dashboard actualiza todos los KPIs en tiempo real
  Y muestra solo datos del eje seleccionado
  Y el tiempo de respuesta es menor a 3 segundos
```

---

## EPIC-07 — Visualización de Red (Grafo)

**Título:** Visualización de Red de Procesos y Sistemas
**Color sugerido:** 🩵 Cian
**Etiquetas:** `grafo`, `visualización`, `red`, `interactivo`
**Story Points estimados (total Epic):** 21

**Descripción:**
Como analista o directivo, necesito una representación visual interactiva tipo grafo de la red de relaciones entre procesos, subprocesos y sistemas tecnológicos, para identificar dependencias, cuellos de botella y oportunidades de integración que no son visibles en tablas.

**Requisitos cubiertos:** RF-56 a RF-64

**User Stories candidatas:**
- US-07-01: Renderizar grafo con nodos y enlaces diferenciados
- US-07-02: Interactividad: drag, zoom, click, panel lateral
- US-07-03: Filtros y búsqueda en el grafo
- US-07-04: Exportar imagen del grafo (PNG/SVG)

**Criterio de aceptación clave (Gherkin):**
```gherkin
DADO que el usuario visualiza el grafo completo con 200 nodos
CUANDO hace click en el nodo "SIRA - Sistema de Información"
ENTONCES el panel lateral derecho muestra: nombre, tipo, estado, responsables y procedimientos asociados
  Y el nodo queda resaltado visualmente
  Y el tiempo de carga inicial del grafo fue menor a 5 segundos
```

---

## EPIC-08 — Búsqueda y Filtros

**Título:** Búsqueda Avanzada y Filtros
**Color sugerido:** 🔵 Azul claro
**Etiquetas:** `búsqueda`, `filtros`, `full-text`, `ux`
**Story Points estimados (total Epic):** 13

**Descripción:**
Como cualquier usuario del sistema, necesito encontrar cualquier entidad (proceso, sistema, persona, proveedor) de forma inmediata mediante búsqueda de texto libre o filtros combinados, para que la consulta rápida ante incidentes o auditorías tome segundos y no minutos.

**Requisitos cubiertos:** RF-65 a RF-73

**User Stories candidatas:**
- US-08-01: Búsqueda global full-text con autocompletado
- US-08-02: Filtros multi-nivel combinables
- US-08-03: Guardar filtros favoritos e historial de búsquedas

**Criterio de aceptación clave (Gherkin):**
```gherkin
DADO que el usuario escribe "SIRA" en la búsqueda global
CUANDO el texto tiene al menos 3 caracteres
ENTONCES el sistema muestra hasta 10 sugerencias de autocompletado en menos de 2 segundos
  Y las sugerencias incluyen entidades de tipo: sistema, proceso, documento
  Y cada sugerencia indica su tipo con un ícono diferenciador
```

---

## EPIC-09 — Reportes e Informes

**Título:** Reportes e Informes Institucionales
**Color sugerido:** 🟤 Café
**Etiquetas:** `reportes`, `pdf`, `excel`, `exportación`
**Story Points estimados (total Epic):** 34

**Descripción:**
Como Director de Planeación o TI, necesito generar reportes ejecutivos y operativos en múltiples formatos (PDF, Excel, CSV) de forma inmediata o programada, para cumplir con requerimientos de auditoría, presentaciones directivas y análisis periódicos sin intervención manual.

**Requisitos cubiertos:** RF-74 a RF-85

**User Stories candidatas:**
- US-09-01: Reporte ejecutivo en PDF con métricas clave
- US-09-02: Reportes operativos (directorio, sistemas por proveedor, carga laboral)
- US-09-03: Exportación en múltiples formatos (Excel, CSV, JSON)
- US-09-04: Programación de reportes automáticos

**Criterio de aceptación clave (Gherkin):**
```gherkin
DADO que el Director selecciona "Generar Reporte Ejecutivo" en el Dashboard
CUANDO confirma la generación con el periodo actual
ENTONCES el sistema genera el PDF en menos de 10 segundos
  Y el PDF incluye: resumen ejecutivo, top 10 sistemas, cobertura por eje, sistemas críticos y huérfanos
  Y el PDF lleva marca de agua, fecha/hora de generación y logo institucional
```

---

## EPIC-10 — Importación y Exportación Masiva

**Título:** Importación y Exportación Masiva de Datos
**Color sugerido:** ⬜ Gris
**Etiquetas:** `importación`, `exportación`, `migración`, `datos`
**Story Points estimados (total Epic):** 21

**Descripción:**
Como Administrador, necesito importar datos masivos desde Excel/CSV y exportar toda la información del sistema en formatos estándar, para poblar el sistema inicialmente con datos existentes y garantizar la portabilidad completa de la información institucional.

**Requisitos cubiertos:** RF-86 a RF-94

**User Stories candidatas:**
- US-10-01: Importación masiva con validación y preview
- US-10-02: Plantillas de importación descargables
- US-10-03: Exportación completa y selectiva del sistema
- US-10-04: Respaldo automático diario con retención 30 días

**Criterio de aceptación clave (Gherkin):**
```gherkin
DADO que el Administrador sube un archivo Excel con 500 registros de sistemas
CUANDO el sistema procesa el archivo
ENTONCES muestra un preview con: registros válidos, inválidos y duplicados
  Y lista los errores de validación con fila y motivo
  Y solo importa al confirmar explícitamente
  Y el proceso completo toma menos de 2 minutos
```

---

## Resumen de Epics

| # | Epic | Story Points | Prioridad |
|---|------|-------------|-----------|
| EPIC-01 | Autenticación y Usuarios | 21 | Alta — Bloquea todo |
| EPIC-02 | Gestión de Procesos | 34 | Alta — Núcleo |
| EPIC-03 | Sistemas Tecnológicos | 34 | Alta — Núcleo |
| EPIC-04 | Gestión de Responsables | 21 | Alta — Núcleo |
| EPIC-05 | Proveedores y Contratos | 34 | Alta — Valor inmediato |
| EPIC-06 | Dashboard y Analítica | 34 | Alta — Valor directivo |
| EPIC-07 | Visualización Grafo | 21 | Media |
| EPIC-08 | Búsqueda y Filtros | 13 | Alta — Usabilidad crítica |
| EPIC-09 | Reportes e Informes | 34 | Media-Alta |
| EPIC-10 | Importación/Exportación | 21 | Media — Migración inicial |
| **TOTAL** | | **267 SP** | |

**Estimación rough de sprints (velocidad 30-40 SP/sprint):** 7-9 sprints → ~4-5 meses para v1.0
