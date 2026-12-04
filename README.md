# Evidencia GA10-220501097-AA3-EV01 — Software instalado en la plataforma del cliente

- **Programa:** Tecnólogo en Análisis y Desarrollo de Software (ADSO) — SENA
- **Ficha:** 3235898
- **Aprendiz:** Ronald Fabián Mendoza Rodríguez
- **Proyecto Formativo:** Construcción de software integrador de tecnologías orientadas a servicios
- **Competencia:** `220501097` — Implementar la solución de software de acuerdo con los requisitos de operación y modelos de referencia
- **Actividad de Aprendizaje:** `GA10-220501097-AA3` — Elaborar el plan de instalación, de acuerdo con los requerimientos
- **Evidencia:** `GA10-220501097-AA3-EV01` — Software instalado en la plataforma del cliente
- **Plataforma seleccionada:** **WIMA** (Windows + IIS / IIS Express + Microsoft SQL Server + ASP.NET)
- **Plantilla HTML5 de prueba:** **Switch** (basada en el catálogo *40 Free HTML landing page templates* de Davide Pacilio en DEV Community)

---

## Estructura del Repositorio

```text
GA10-220501097-AA3-EV01/
├── README.md
├── .gitignore
├── 00_Prompt_Maestro_Corregido.md
├── documento/
│   ├── GA10-220501097-AA3-EV01_Software_Instalado_Plataforma_Cliente.docx
│   └── GA10-220501097-AA3-EV01_Software_Instalado_Plataforma_Cliente.pdf
├── app_wima_landing/
│   ├── index.html
│   ├── 404.html
│   ├── web.config
│   ├── css/styles.css
│   ├── js/main.js
│   ├── img/hero-illustration.svg
│   ├── sql/schema_wima_sqlserver.sql
│   └── aspnet_diagnostico/
│       ├── WimaDiagnostico.csproj
│       └── Program.cs
├── scripts_despliegue/
│   ├── desplegar_wima_local.ps1
│   ├── verificar_entorno_wima.py
│   └── tests/
│       └── test_despliegue_wima.py
├── capturas/
│   ├── 01_arquitectura_plataforma_wima.png
│   ├── 02_flujo_instalacion_despliegue.png
│   ├── 03_comparativa_plataformas_sena.png
│   ├── 04_auditoria_entorno_wima_local.png
│   ├── 05_plantilla_landing_modo_oscuro.png
│   ├── 06_plantilla_landing_modo_claro.png
│   ├── 07_plantilla_landing_movil.png
│   └── 08_verificacion_http_iis_express.png
└── reportes/
    ├── auditoria_wima_local.json
    └── auditoria_wima_local.md
```

---

## Cómo Ejecutar y Verificar los Aplicativos

### 1. Auditar el entorno WIMA del equipo cliente (Python 3)
```powershell
python scripts_despliegue/verificar_entorno_wima.py
```
Genera el diagnóstico real del sistema operativo, IIS / IIS Express, Microsoft SQL Server, .NET SDK, integridad de la plantilla y puertos en `reportes/auditoria_wima_local.json` y `reportes/auditoria_wima_local.md`.

### 2. Ejecutar pruebas automatizadas de integridad
```powershell
python scripts_despliegue/tests/test_despliegue_wima.py
```

### 3. Desplegar localmente la plantilla HTML5 en IIS Express (WIMA)
```powershell
powershell -ExecutionPolicy Bypass -File scripts_despliegue/desplegar_wima_local.ps1 -Puerto 8080
```
Luego abra en su navegador: `http://localhost:8080`

### 4. Desplegar el módulo diagnóstico ASP.NET (opcional para validar el pilar dinámico WIMA)
```powershell
cd app_wima_landing/aspnet_diagnostico
dotnet run
```
Expone el panel de diagnóstico y los endpoints `/api/salud` y `/api/servidor` junto con la plantilla estática.

### 5. Desplegar en IIS completo (Opcional con permisos de Administrador)
Copie el contenido de `app_wima_landing/` en `C:\inetpub\wwwroot\landing-switch\` y cree un Sitio o Aplicación en el **Administrador de IIS (`inetmgr`)** apuntando a dicha ruta.

---

## Subida a GitHub
Para publicar esta evidencia en su cuenta de GitHub:
```bash
cd GA10-220501097-AA3-EV01
git init
git add .
git commit -m "Evidencia GA10-220501097-AA3-EV01: Despliegue local en plataforma WIMA y plantilla HTML5"
git branch -M main
git remote add origin https://github.com/rmendozar1978/GA10-220501097-AA3-EV01-Plataforma-WIMA.git
git push -u origin main
```
