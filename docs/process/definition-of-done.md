# Definition of Done (DoD) — SGPTA
**Universidad del Valle | Stack: Django REST Framework + React + Vite + PostgreSQL**
Versión: 1.0 | Fecha: 2026-05-19

---

Una User Story se considera **DONE** cuando cumple **todos** los criterios siguientes:

---

## 1. Código

- [ ] El código está en una rama `feat/US-XX-descripcion` y el PR fue aprobado por al menos 1 revisor
- [ ] Sin conflictos de merge con `develop`
- [ ] Sin código comentado o debug (`print()`, `console.log()`, `debugger`)
- [ ] Nombres descriptivos en variables, funciones y clases (sin abreviaciones crípticas)
- [ ] Sin secretos ni credenciales hardcodeadas — usar variables de entorno

## 2. Backend (Django REST Framework)

- [ ] Endpoint documentado automáticamente en drf-spectacular (OpenAPI 3.0)
- [ ] Serializer con validaciones completas para todos los campos del modelo
- [ ] Permisos RBAC implementados con `permission_classes` en cada ViewSet
- [ ] Migraciones de BD generadas (`makemigrations`) y reversibles (`migrate --backwards`)
- [ ] Sin consultas N+1 — usar `select_related` / `prefetch_related` donde aplique
- [ ] Rate limiting configurado en endpoints de autenticación
- [ ] Errores de dominio retornan códigos HTTP apropiados (400, 401, 403, 404, 409)
- [ ] Logs estructurados con nivel apropiado (DEBUG/INFO/WARNING/ERROR) — sin `print()`

## 3. Frontend (React + Vite + MUI)

- [ ] Componente tiene su historia en Storybook (estados: default, loading, error, empty)
- [ ] Usa tokens del tema MUI (`theme.palette.primary`, `theme.spacing()`) — sin colores hardcodeados
- [ ] Feedback visual implementado: spinner en carga, mensaje en error, confirmación en éxito
- [ ] Confirmación antes de acciones destructivas (diálogo `¿Está seguro?`)
- [ ] Formularios validados con `react-hook-form` + `zod` antes de enviar al backend
- [ ] Responsive verificado en: 1366×768 (escritorio), 1280×720 (laptop), 1024×768 (tablet)
- [ ] Navegación por teclado funcional (Tab, Enter, Esc)
- [ ] Breadcrumbs actualizados (si la pantalla es de detalle o sub-nivel)
- [ ] Contraste de colores verificado (no usar `--marca-claro` en texto pequeño)

## 4. Pruebas

- [ ] Tests unitarios escritos para la lógica de negocio del servicio/serializer
- [ ] Tests de integración para el endpoint principal de la US (usando `APITestCase` de DRF)
- [ ] Cobertura de tests ≥ 70% en los archivos nuevos o modificados
- [ ] Todos los criterios de aceptación Gherkin tienen al menos un test automatizado
- [ ] Tests pasan en el contenedor Docker: `docker compose run --rm backend python manage.py test`

## 5. Base de Datos

- [ ] Migración incluida en el PR si se modificaron modelos
- [ ] Migración es reversible (probada con `migrate app_name <migration_anterior>`)
- [ ] Índices creados para campos usados en filtros o búsquedas frecuentes
- [ ] Integridad referencial respetada (ForeignKey con `on_delete` apropiado)

## 6. Seguridad

- [ ] Entrada del usuario sanitizada (DRF serializers + validadores explícitos)
- [ ] Errores técnicos no expuestos al usuario (usar mensajes genéricos en producción)
- [ ] Endpoint protegido con autenticación JWT (`IsAuthenticated`) o explícitamente público
- [ ] Sin vulnerabilidades OWASP básicas: no SQL crudo, no f-strings en queries

## 7. Documentación y Proceso

- [ ] `CHANGELOG.md` actualizado con la US y número de versión
- [ ] Taiga: US movida a columna `Done` con el link al PR
- [ ] Si la US introduce una decisión técnica relevante: ADR creado o actualizado
- [ ] Convención de commits seguida: `feat(módulo): descripción corta #US-XX`

---

> **Regla de oro:** Si algún punto no aplica a la US (ej: una US sin migraciones), márcalo como N/A con justificación en el PR. No omitir silenciosamente.
