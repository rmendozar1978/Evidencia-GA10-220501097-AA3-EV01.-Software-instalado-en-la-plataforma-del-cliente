# Auditoría del Entorno Cliente — Plataforma WIMA

- **Evidencia:** `GA10-220501097-AA3-EV01`
- **Fecha (UTC):** `2026-12-04T01:22:45Z`
- **Dictamen técnico:** **APTO PARA DESPLIEGUE WIMA**

## 1. Equipo Cliente
- **Host:** `VALSISRGCGSP524` (AMD64)
- **Núcleos lógicos:** 12
- **Espacio libre en disco:** 57.33 GB

## 2. Verificación de los 4 Pilares WIMA
| Pilar | Estado | Detalle observado |
|---|---|---|
| **W — Windows** | Disponible | Windows 11 (Build 10.0.26200) |
| **I — IIS / IIS Express** | Disponible | IIS Express: `C:\Program Files\IIS Express\iisexpress.exe` · wwwroot: `False` |
| **M — MS SQL Server** | Disponible | SQL2022: `True` · sqlcmd: `C:\Program Files\Microsoft SQL Server\Client SDK\ODBC\170\Tools\Binn\sqlcmd.EXE` |
| **A — ASP.NET / .NET** | Disponible | .NET SDK `11.0.100` |

## 3. Integridad del Producto de Prueba (`app_wima_landing/`)
| Archivo | Estado |
|---|---|
| `index.html` | OK |
| `404.html` | OK |
| `web.config` | OK |
| `css/styles.css` | OK |
| `js/main.js` | OK |
| `img/hero-illustration.svg` | OK |
| `sql/schema_wima_sqlserver.sql` | OK |
| `aspnet_diagnostico/WimaDiagnostico.csproj` | OK |
| `aspnet_diagnostico/Program.cs` | OK |

- **`web.config` XML válido:** `True`
