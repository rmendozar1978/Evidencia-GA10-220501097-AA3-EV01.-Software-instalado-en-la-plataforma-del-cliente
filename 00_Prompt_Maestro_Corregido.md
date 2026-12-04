# Prompt Maestro Corregido y Perfeccionado — Evidencia GA10-220501097-AA3-EV01

> **Correcciones y mejoras aplicadas respecto al prompt original:**
> 1. **Ortografía, redacción y claridad técnica:** se corrigen errores tipográficos del borrador inicial (*"Promt"* → *"Prompt"*, *"mcorreciones"* → *"correcciones"*, *"no olvidfes"* → *"no olvides"*, *"Github"* → *"GitHub"*) y se estructura el requerimiento con verbos imperativos claros.
> 2. **Alineación curricular SENA ("Identificación de requerimientos"):** se integra explícitamente el marco conceptual del componente formativo SENA *Identificación de requerimientos* (abril de 2024): clasificación de requerimientos funcionales y no funcionales (Sommerville, 2011), especificación mediante la **Tabla 1**, análisis de plataformas (**LAMP, WAMP, XAMPP, WXCF, XATMJ, WIMA**) e introducción a máquinas virtuales y contenedores.
> 3. **Coherencia con el entorno real del cliente:** se exige seleccionar una plataforma tecnológica verificable en el equipo de trabajo (**WIMA**: Windows + IIS / IIS Express + Microsoft SQL Server + ASP.NET) y una plantilla HTML5 gratuita real procedente de la referencia sugerida (`https://dev.to/davidepacilio/40-free-html-landing-page-templates-3gfp`, plantilla *Switch*).
> 4. **Aplicativos funcionales y automatización:** se solicita no solo el montaje estático de la plantilla HTML5, sino también su configuración profesional para IIS (`web.config`), script de base de datos T-SQL para SQL Server (`schema_wima_sqlserver.sql`), módulo de diagnóstico ASP.NET (`WimaDiagnostico`), auditor de entorno en Python (`verificar_entorno_wima.py`), script de despliegue local (`desplegar_wima_local.ps1`) y pruebas unitarias automatizadas (`test_despliegue_wima.py`).
> 5. **Estructura documental académica completa:** se exige que el informe escrito se entregue en formatos editables y portables (`.docx` y `.pdf`) con **portada, tabla de contenido, introducción, objetivo general, objetivos específicos, desarrollo paso a paso ilustrado con capturas e imágenes descriptivas, proyecciones, conclusiones y bibliografía en APA 7.ª edición**, además de la estructura lista para publicar en GitHub.
> 6. **Veracidad técnica estricta:** toda captura, medición, auditoría o prueba reportada debe ejecutarse realmente en el entorno local sin inventar resultados ni ocultar limitaciones del entorno de pruebas.

---

## Prompt Perfeccionado (Listo para usar)

```markdown
Actúa como un equipo experto en Arquitectura de Despliegue, Administración de Servidores Web Windows (IIS / WIMA) y Desarrollo Web Frontend/Backend, encargado de elaborar de manera completa, verificable y lista para entregar la evidencia SENA:

- **Programa:** Tecnólogo en Análisis y Desarrollo de Software (ADSO).
- **Proyecto Formativo:** Construcción de software integrador de tecnologías orientadas a servicios.
- **Competencia:** 220501097 — Implementar la solución de software de acuerdo con los requisitos de operación y modelos de referencia.
- **Actividad de Aprendizaje:** GA10-220501097-AA3 — Elaborar el plan de instalación, de acuerdo con los requerimientos.
- **Evidencia:** GA10-220501097-AA3-EV01 — Software instalado en la plataforma del cliente.
- **Material de formación obligatorio:** Componente formativo SENA *"Identificación de requerimientos"* (Grupo de Ejecución de la Formación Virtual, abril de 2024).

### OBJETIVO DEL DESPLIEGUE
Seleccionar una plataforma de desarrollo e implantación estudiada en el componente formativo (**WIMA**: Windows + IIS / IIS Express + Microsoft SQL Server + ASP.NET) y una plantilla HTML5 gratuita de Internet basada en el catálogo de Davide Pacilio (`https://dev.to/davidepacilio/40-free-html-landing-page-templates-3gfp`, plantilla **Switch**), para realizar el montaje completo de un servidor de aplicaciones local, desplegar localmente la plantilla web y documentar el paso a paso con imágenes descriptivas y capturas de pantalla reales.

### ENTREGABLES OBLIGATORIOS QUE DEBES GENERAR

1. **Estructura de repositorio lista para GitHub (`GA10-220501097-AA3-EV01/`):**
   - `README.md` completo con guía de instalación, uso de aplicativos, verificación y comandos `git` para publicar en GitHub.
   - `.gitignore` y carpetas organizadas (`documento/`, `app_wima_landing/`, `scripts_despliegue/`, `capturas/`, `reportes/`).

2. **Aplicativos y producto de prueba funcional (`app_wima_landing/` y `scripts_despliegue/`):**
   - **Plantilla HTML5 gratuita (*Switch*):** HTML5 semántico, CSS3 responsivo con conmutador interactivo de modo oscuro/claro, menú adaptable a dispositivos móviles, sección de características, planes, preguntas frecuentes (FAQ) y formulario de contacto demostrativo, sin dependencias externas rotas.
   - **Configuración de servidor IIS (`web.config` y `404.html`):** documento predeterminado, tipos MIME modernos (`.svg`, `.json`, `.woff2`), cabeceras de seguridad HTTP y manejo personalizado de errores 404.
   - **Integración completa de la pila WIMA:** script T-SQL (`sql/schema_wima_sqlserver.sql`) para Microsoft SQL Server y proyecto de diagnóstico en ASP.NET (`aspnet_diagnostico/`).
   - **Herramienta auditora y de despliegue local:** `verificar_entorno_wima.py` (audita SO, IIS/IIS Express, SQL Server, .NET, puertos e integridad de archivos, generando reportes reales en JSON y Markdown), `desplegar_wima_local.ps1` (levanta IIS Express en `http://localhost:8080`) y suite de pruebas automatizadas `test_despliegue_wima.py`.

3. **Evidencia escrita completa (`documento/` en `.docx` editable y `.pdf`):**
   Debe cumplir normas básicas de presentación de documentos escritos (APA 7.ª edición / lineamientos SENA) e incluir obligatoriamente:
   - **Portada institucional** (Programa, Ficha, Proyecto Formativo, Competencia, AA, Evidencia, Aprendiz, Ciudad y Fecha).
   - **Tabla de contenido** con estilos de título editables.
   - **Introducción** contextualizada en el alistamiento de infraestructura y despliegue local.
   - **Objetivo general**.
   - **Objetivos específicos** (medibles y alineados con requerimientos, instalación de plataforma, despliegue y verificación).
   - **Marco conceptual y análisis de requerimientos:** clasificación funcional/no funcional (Sommerville, 2011), especificación con la Tabla 1 del componente formativo, comparativa de plataformas (**LAMP, WAMP, XAMPP, WXCF, XATMJ, WIMA**), máquinas virtuales vs. contenedores, y justificación de la selección de **WIMA** y la plantilla **Switch**.
   - **Informe paso a paso de instalación de la plataforma y montaje del producto:** fases detalladas desde la auditoría previa del cliente hasta la instalación/habilitación de IIS/IIS Express, SQL Server, .NET, configuración de `web.config`, despliegue local de la plantilla y verificación funcional, acompañado de **diagramas descriptivos y capturas de pantalla reales**.
   - **Documentación de los aplicativos creados y resultados reales de pruebas**.
   - **Proyecciones** (paso a producción en IIS / Windows Server, HTTPS/TLS, contenedores Docker y CI/CD).
   - **Conclusiones**.
   - **Bibliografía** en formato APA 7.ª edición (incluyendo todas las fuentes consultadas).

### REGLAS DE CALIDAD Y VERACIDAD
- Redacta en español técnico formal, con excelente ortografía y cohesión.
- Ejecuta las auditorías, pruebas unitarias y capturas de renderizado reales sobre los archivos generados, reportando únicamente datos observados y verificables.
```
