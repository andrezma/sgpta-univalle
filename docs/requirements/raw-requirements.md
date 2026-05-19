# Requisitos en Bruto — SGPTA
## Sistema de Gestión de Procesos y Arquitectura Tecnológica Universitaria
**Universidad del Valle — Oficina de Planeación y Transformación Digital**
Versión: 1.0 | Fecha Fuente: 19-Mar-2026 | Capturado: 14-May-2026

---

## Contexto del Problema

La Universidad del Valle carece de un sistema centralizado para documentar y visualizar su arquitectura de procesos y los sistemas tecnológicos que los soportan. Esta dispersión genera:

- **Tiempos de respuesta elevados ante incidentes**: sin contactos inmediatos de responsables y proveedores
- **Dificultad en auditorías**: preparación manual de reportes toma días
- **Presupuesto TI sin visibilidad**: no hay cruce entre procesos críticos y costos de sistemas
- **Contratos vencidos sin detección oportuna**: sin alertas automáticas

---

## Usuarios y Roles

| Rol | Perfil | Permisos |
|-----|--------|----------|
| Administrador | TI / Planeación | Acceso completo, eliminar registros críticos |
| Analista de Procesos | Planeación | Lectura/escritura procesos y sistemas |
| Consultor / Auditor | Externo / Control | Solo lectura |
| Director de TI | Dirección TI | Gestión sistemas, responsables, proveedores |

---

## Requisitos Funcionales

### Módulo 1 — Autenticación y Usuarios (RF-01 a RF-08)
- RF-01: Registro con username, email, contraseña, rol
- RF-02: Login con credenciales
- RF-03: Logout con invalidación de sesión
- RF-04: Roles: Administrador, Analista, Consultor, Director TI
- RF-05: Permisos granulares por rol (RBAC)
- RF-06: Edición de perfil (contraseña, datos, notificaciones)
- RF-07: Recuperación de contraseña vía email
- RF-08: Cierre automático de sesión a los 30 min de inactividad

### Módulo 2 — Gestión de Procesos (RF-09 a RF-17)
**Jerarquía:** Eje → Proceso → Subproceso → Procedimiento → Documento

- RF-09: Gestionar EJES (Estratégicos, Misionales, Soporte, Control y Evaluación)
- RF-10: CRUD Procesos (código, nombre, descripción, eje)
- RF-11: CRUD Subprocesos (código, nombre, descripción, proceso padre)
- RF-12: CRUD Procedimientos (descripción, orden, subproceso padre)
- RF-13: CRUD Documentos (código MP-XX-YY-ZZ, título, versión, fecha, estado)
- RF-14: Asociar múltiples documentos a un procedimiento (N:M)
- RF-15: Asociar múltiples procedimientos a un documento (N:M)
- RF-16: Validar integridad jerárquica: prohibir eliminar padre con hijos
- RF-17: Vista árbol jerárquica: Eje > Proceso > Subproceso > Procedimiento

### Módulo 3 — Sistemas Tecnológicos (RF-18 a RF-26)
- RF-18: CRUD Sistemas (nombre, tipo, descripción, URL, versión, estado, criticidad, fecha implementación, costo anual)
- RF-19: Tipos: Interno, Comercial, Open Source, SaaS
- RF-20: Estados: Activo, Inactivo, Deprecado, En evaluación
- RF-21: Criticidad: Crítica, Alta, Media, Baja
- RF-22: Asociar múltiples sistemas a procedimiento (N:M)
- RF-23: Asociar múltiples procedimientos a sistema (N:M)
- RF-24: Marcar sistema como principal (cuando hay múltiples para un procedimiento)
- RF-25: Calcular automáticamente: N° procedimientos, si es huérfano (1 proc.), si es crítico (10+ proc.)
- RF-26: Validar: Sistema Comercial/SaaS debe tener proveedor; Interno no requiere

### Módulo 4 — Responsables (RF-27 a RF-37)
- RF-27: CRUD Personas (nombres, apellidos, email, teléfono, cargo, dependencia, estado, foto)
- RF-28: Asignar responsables (persona o proveedor) a sistemas
- RF-29: Roles de responsabilidad: Líder Técnico, Líder Funcional, Desarrollador, Soporte
- RF-30: Responsable en un sistema puede ser persona O proveedor, no ambos para el mismo rol
- RF-31: Líder Funcional siempre debe ser persona interna (nunca proveedor)
- RF-32: Marcar responsable como principal
- RF-33: Agregar notas a asignación de responsable
- RF-34: Mostrar datos de contacto completos en vista de sistema
- RF-35: Consulta cruzada: sistemas por persona / personas por sistema
- RF-36: Generar directorio de contactos
- RF-37: Calcular carga de trabajo por persona (N° sistemas, N° procedimientos)

### Módulo 5 — Proveedores y Contratos (RF-38 a RF-46)
- RF-38: CRUD Proveedores (nombre, NIT, email, teléfono, web, dirección)
- RF-39: Gestionar info contractual (tipo, vigencia desde-hasta, monto)
- RF-40: Validar NIT único
- RF-41: Asociar proveedor a múltiples sistemas
- RF-42: Vista de sistemas que provee y procedimientos afectados
- RF-43: Alertas automáticas vencimiento (30, 60, 90 días)
- RF-44: Enviar notificaciones a Director TI y responsables
- RF-45: Renovar contrato (nuevas fechas, monto, histórico)
- RF-46: Calcular monto total contratos activos y por vencer

### Módulo 6 — Dashboard y Analítica (RF-47 a RF-55)
- RF-47: KPIs en tiempo real (totales, % sistematización, alertas)
- RF-48: Top 10 sistemas más utilizados (barras)
- RF-49: Distribución por eje (torta/barras)
- RF-50: Cobertura sistematización por subproceso (barras %)
- RF-51: Listar sistemas huérfanos (1 procedimiento)
- RF-52: Listar sistemas críticos (10+ procedimientos)
- RF-53: Subprocesos con alta dependencia (5+ sistemas)
- RF-54: Filtrar dashboard por eje, fechas, estado, criticidad
- RF-55: Actualizar métricas en tiempo real

### Módulo 7 — Visualización de Red / Grafo (RF-56 a RF-64)
- RF-56: Grafo con nodos (Procesos, Subprocesos, Sistemas) y enlaces
- RF-57: Nodos diferenciados por color según tipo
- RF-58: Enlaces diferenciados: jerárquicos (punteado), uso (sólido), grosor proporcional
- RF-59: Interactividad: click, drag, zoom, pan, hover
- RF-60: Panel lateral con detalles al hacer click en nodo
- RF-61: Filtrar grafo por tipo, eje, estado
- RF-62: Búsqueda en tiempo real con resaltado
- RF-63: Resetear vista del grafo
- RF-64: Exportar imagen del grafo (PNG/SVG)

### Módulo 8 — Búsqueda y Filtros (RF-65 a RF-73)
- RF-65: Búsqueda global full-text en todas las entidades
- RF-66: Búsqueda avanzada con múltiples campos y operadores lógicos
- RF-67: Autocompletado (máx 10 sugerencias)
- RF-68: Filtros multi-nivel: eje, proceso, subproceso, estado, criticidad, tiene/no sistema, tiene/no responsable
- RF-69: Combinar múltiples filtros simultáneamente
- RF-70: Mostrar cantidad de resultados en tiempo real
- RF-71: Guardar filtros favoritos con nombre
- RF-72: Historial de búsquedas (últimas 10)
- RF-73: Ordenar resultados por nombre, fecha, N° relaciones, relevancia

### Módulo 9 — Reportes e Informes (RF-74 a RF-85)
- RF-74: Reporte ejecutivo (resumen, top 10, distribución, cobertura, críticos, huérfanos, recomendaciones)
- RF-75: Directorio de responsables con contactos
- RF-76: Reporte de sistemas por proveedor
- RF-77: Reporte de carga de trabajo por persona
- RF-78: Alertas de contratos próximos a vencer
- RF-79: Matriz de relaciones Proceso×Sistema
- RF-80: Listado de procedimientos filtrable
- RF-81: Exportar: Excel (.xlsx), PDF, CSV, JSON
- RF-82: Personalizar reportes (secciones, logo, notas, periodo)
- RF-83: Incluir fecha/hora generación en reportes
- RF-84: Marca de agua del sistema
- RF-85: Programar generación automática (diario, semanal, mensual)

### Módulo 10 — Importación y Exportación (RF-86 a RF-94)
- RF-86: Importación masiva desde Excel/CSV: procesos, sistemas, relaciones, personas, proveedores
- RF-87: Validar formato (columnas, tipos, duplicados) antes de importar
- RF-88: Plantillas de importación con ejemplos descargables
- RF-89: Preview antes de confirmar importación
- RF-90: Importación incremental (actualizar existentes + agregar nuevos)
- RF-91: Exportación completa de todos los datos
- RF-92: Exportación selectiva con filtros
- RF-93: Incluir metadatos en exportaciones (fecha, usuario, versión)
- RF-94: Respaldo automático diario con retención de 30 días

---

## Requisitos No Funcionales — Resumen

| Categoría | Métricas Clave |
|-----------|----------------|
| Rendimiento | Dashboard <3s, Búsqueda <2s, Grafo <5s, 50 concurrent (escala a 100) |
| Seguridad | bcrypt, HTTPS, RBAC, CSRF, SQL Injection, XSS, Rate limiting, Auditoría |
| Usabilidad | <2h capacitación, Material Design, Responsive (1366×768+), Breadcrumbs |
| Confiabilidad | 99% disponibilidad 7am-7pm, Backups diarios, Transacciones atómicas |
| Mantenibilidad | SOLID, Tests >70% cobertura, SemVer, Migraciones versionadas |
| Portabilidad | Chrome/Firefox/Edge/Safari, Docker, PostgreSQL, Open Source |
| Escalabilidad | 20K procedimientos, 200 sistemas, 500 usuarios registrados |
| Compatibilidad | LDAP opcional, API REST documentada, UTF-8, ISO 8601 |

---

## Flujos Críticos de Negocio

1. **Incidente 3AM**: Buscar sistema → contacto responsable/proveedor → escalar en <45 min
2. **Documentar proceso nuevo**: Eje → Proceso → Sub → Procedimiento → Sistema → Responsable → Alerta contrato
3. **Informe Consejo Directivo**: Dashboard → filtrar → identificar brecha → reporte PDF en <5s → presentar desde tablet
4. **Gestión vencimiento contrato**: Alerta automática 6AM → email → evaluar impacto → renovar → histórico

---

## ROI Esperado
- 90% reducción tiempo de búsqueda
- 85% reducción tiempo generación de reportes
- 20-30% ahorro potencial en presupuesto TI
- 70% reducción preparación de auditorías
