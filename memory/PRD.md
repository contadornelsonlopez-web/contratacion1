# Sistema de Contratación Pública - PRD

## Problema Original
Sistema completo de gestión de contratación pública para instituciones educativas colombianas, con generación automática de 24 formatos de documentos legales.

## Usuario y Credenciales
- **Usuario**: gerencia@afinsas
- **Contraseña**: 98564132

## Características Principales Implementadas

### ✅ Módulo de Autenticación
- Login con JWT
- Token fijo para desarrollo: `contratacion_publica_token_2024`

### ✅ Módulo de Vigencias
- CRUD completo
- Vigencias de 2020 a 2050
- 31 vigencias creadas

### ✅ Módulo de Proveedores
- **Personas Naturales**: nombres, apellidos, cédula, dirección, teléfono, correo
- **Personas Jurídicas**: razón social, NIT, representante legal, dirección, teléfono, correo

### ✅ Módulo de Entidades
- NIT, nombre, municipio, dirección, teléfono, correo
- Nombre y cédula del rector
- Logo de entidad y firma del rector (opcional)

### ✅ Módulo de Procesos de Contratación
- Número de proceso automático
- Objeto del contrato, valor presupuestado, plazo
- CDP, rubro presupuestal, fuente de recursos
- Estados: Borrador, En Proceso, Adjudicado, En Ejecución, Finalizado
- Asignación de proveedor adjudicado
- Items/especificaciones del proceso

### ✅ Sistema de 24 Formatos (NUEVO - Enero 2025)
- **Plantillas HTML independientes** en `/app/backend/plantillas_html.py`
- **24 formatos** que replican el diseño del documento Word original
- **Variables dinámicas** como `{{objeto_contrato}}`, `{{valor}}`, `{{fecha}}`
- **Vista previa HTML** en iframe dentro del diálogo
- **Exportación a PDF** usando WeasyPrint
- **Disponibilidad según estado**: Formatos 1-7 en Borrador, más formatos según avance del proceso

#### Lista de Formatos:
1. Estudios Previos
2. Resolución de Apertura
3. Invitación Pública
4. Acta de Apertura del Proceso
5. Acta Designación Evaluador
6. Presupuesto Oficial
7. Acta Inicio Recepción Propuestas
8. Acta Cierre y Apertura de Sobres
9. Informe Recepción de Ofertas
10. Evaluación y Publicación Resultados
11. Acta Recepción Observaciones
12. Respuesta a Observaciones
13. Resolución de Adjudicación
14. Comunicación Aceptación Oferta
15. Contrato
16. Anexo 1 - Especificaciones Técnicas
17. Anexo 2 - Interventoría
18. Acta de Inicio
19. Acta de Finalización
20. Recibido a Satisfacción
21. Acta de Liquidación
22. Certificación de Experiencia
23. Declaración No Inhabilidades
24. Aceptación del Contrato

## Arquitectura Técnica

### Backend (FastAPI)
- `/app/backend/server.py` - API principal
- `/app/backend/formatos.py` - Lógica de datos de formatos
- `/app/backend/plantillas_html.py` - 24 plantillas HTML con estilos CSS

### Frontend (React)
- `/app/frontend/src/App.js` - Aplicación monolítica (>2000 líneas)
- Componentes: FormatosLista, FormatoViewer
- Usa Shadcn/UI, TailwindCSS

### Base de Datos (MongoDB)
- Colecciones: vigencias, personas_naturales, personas_juridicas, entidades, procesos

## Endpoints Principales

### Autenticación
- `POST /api/auth/login`
- `GET /api/auth/verify`

### Procesos
- `GET /api/procesos`
- `POST /api/procesos`
- `GET /api/procesos/{id}`
- `PUT /api/procesos/{id}/estado`

### Formatos
- `GET /api/formatos` - Lista de 24 formatos
- `GET /api/procesos/{id}/formatos` - Formatos disponibles para un proceso
- `GET /api/procesos/{id}/formato/{formato_id}/html` - HTML renderizado
- `GET /api/procesos/{id}/formato/{formato_id}/pdf` - PDF descargable

## Tests
- `/app/tests/test_contratacion_api.py` - 20 tests de backend
- Todos los tests pasando (100%)

## Backlog / Tareas Futuras

### P1 - Alta Prioridad
- [ ] Refactorizar App.js en componentes separados
- [ ] Agregar validaciones de formulario más robustas

### P2 - Media Prioridad
- [ ] Editor de plantillas desde la UI (administrador)
- [ ] Historial de cambios en procesos
- [ ] Búsqueda y filtrado avanzado

### P3 - Baja Prioridad
- [ ] Reportes estadísticos
- [ ] Notificaciones por email
- [ ] Multi-usuario con roles

## Información del Entorno
- **URL Preview**: https://afinsas-docs.preview.emergentagent.com
- **Backend Port**: 8001
- **Frontend Port**: 3000
- **MongoDB**: localhost:27017

## Última Actualización
- **Fecha**: Enero 14, 2025
- **Tarea**: Actualización de contenido completo de las 24 plantillas PDF desde documento Word original
- **Estado**: ✅ Completado y testeado (36/36 tests pasaron)

## Historial de Cambios Recientes

### Enero 14, 2025
- ✅ Instaladas dependencias de WeasyPrint (libpangoft2, libpangocairo)
- ✅ Actualizado contenido de las 24 plantillas HTML con texto legal completo
- ✅ Verificados encabezados repetidos y numeración de páginas en PDFs
- ✅ Tests automatizados: 36/36 pasados
- ✅ Funcionalidades previas verificadas:
  - Formateo de cédula/NIT
  - Edición de procesos en borrador
  - Carga de imagen para cotizaciones
  - Logo de empresa en login y sidebar
  - Descarga de PDFs desde frontend
