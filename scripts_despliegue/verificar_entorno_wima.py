#!/usr/bin/env python3
"""Auditor técnico del entorno WIMA y del despliegue local de la plantilla HTML5 Switch."""

from __future__ import annotations

import json
import os
import platform
import shutil
import socket
import subprocess
import xml.etree.ElementTree as ET
from datetime import datetime, timezone
from pathlib import Path


BASE_DIR = Path(__file__).resolve().parents[1]
APP_DIR = BASE_DIR / "app_wima_landing"
REPORT_DIR = BASE_DIR / "reportes"


def run_cmd(cmd: list[str]) -> str | None:
    try:
        res = subprocess.run(cmd, capture_output=True, text=True, timeout=8, check=False)
        out = (res.stdout or res.stderr or "").strip()
        return out.splitlines()[0] if out else None
    except Exception:
        return None


def is_port_free(port: int) -> bool:
    try:
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as sock:
            sock.settimeout(0.5)
            return sock.connect_ex(("127.0.0.1", port)) != 0
    except Exception:
        return True


def check_web_config(path: Path) -> dict[str, object]:
    if not path.exists():
        return {"existe": False, "xml_valido": False, "default_document": False}
    try:
        tree = ET.parse(path)
        root = tree.getroot()
        has_default = root.find(".//defaultDocument") is not None
        has_errors = root.find(".//httpErrors") is not None
        return {
            "existe": True,
            "xml_valido": True,
            "default_document": has_default,
            "http_errors_personalizado": has_errors,
        }
    except ET.ParseError as exc:
        return {"existe": True, "xml_valido": False, "error": str(exc)}


def audit_environment() -> dict[str, object]:
    iis_express = Path(r"C:\Program Files\IIS Express\iisexpress.exe")
    iis_wwwroot = Path(r"C:\inetpub\wwwroot")
    sql2022_dir = Path(r"C:\SQL2022")
    sqlcmd_path = shutil.which("sqlcmd") or shutil.which("SQLCMD.EXE")
    dotnet_path = shutil.which("dotnet")
    edge_path = Path(r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe")

    required_files = [
        "index.html",
        "404.html",
        "web.config",
        "css/styles.css",
        "js/main.js",
        "img/hero-illustration.svg",
        "sql/schema_wima_sqlserver.sql",
        "aspnet_diagnostico/WimaDiagnostico.csproj",
        "aspnet_diagnostico/Program.cs",
    ]
    files_status = {rel: (APP_DIR / rel).is_file() for rel in required_files}
    web_config_info = check_web_config(APP_DIR / "web.config")

    disk_usage = shutil.disk_usage(BASE_DIR)
    dotnet_ver = run_cmd([dotnet_path, "--version"]) if dotnet_path else None

    pilares_wima = {
        "W_Windows": {
            "disponible": platform.system() == "Windows",
            "detalle": f"{platform.system()} {platform.release()} (Build {platform.version()})",
        },
        "I_IIS": {
            "disponible": iis_express.is_file() or iis_wwwroot.is_dir(),
            "iis_express_ruta": str(iis_express) if iis_express.is_file() else None,
            "inetpub_wwwroot_existe": iis_wwwroot.is_dir(),
        },
        "M_MS_SQL_Server": {
            "disponible": sql2022_dir.is_dir() or bool(sqlcmd_path),
            "carpeta_sql2022": sql2022_dir.is_dir(),
            "sqlcmd_ruta": sqlcmd_path,
        },
        "A_ASP_NET": {
            "disponible": bool(dotnet_path),
            "dotnet_sdk": dotnet_ver,
            "dotnet_ruta": dotnet_path,
        },
    }

    todos_pilares = all(v["disponible"] for v in pilares_wima.values())
    todos_archivos = all(files_status.values()) and bool(web_config_info.get("xml_valido"))

    dictamen = "APTO PARA DESPLIEGUE WIMA" if (todos_pilares and todos_archivos) else "REQUIERE REVISIÓN"

    return {
        "evidencia": "GA10-220501097-AA3-EV01",
        "fecha_auditoria_utc": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "equipo": {
            "hostname": socket.gethostname(),
            "arquitectura": platform.machine(),
            "nucleos_logicos": os.cpu_count(),
            "disco_libre_gb": round(disk_usage.free / (1024**3), 2),
            "navegador_edge": str(edge_path) if edge_path.is_file() else None,
        },
        "pilares_wima": pilares_wima,
        "red_local": {
            "puerto_8080_disponible": is_port_free(8080),
            "puerto_80_disponible": is_port_free(80),
        },
        "integridad_plantilla": {
            "archivos_requeridos": files_status,
            "web_config": web_config_info,
        },
        "dictamen": dictamen,
    }


def write_reports(report: dict[str, object]) -> tuple[Path, Path]:
    REPORT_DIR.mkdir(parents=True, exist_ok=True)
    json_path = REPORT_DIR / "auditoria_wima_local.json"
    md_path = REPORT_DIR / "auditoria_wima_local.md"

    json_path.write_text(json.dumps(report, indent=2, ensure_ascii=False), encoding="utf-8")

    pilares = report["pilares_wima"]
    equipo = report["equipo"]
    archivos = report["integridad_plantilla"]["archivos_requeridos"]

    lines = [
        "# Auditoría del Entorno Cliente — Plataforma WIMA",
        "",
        f"- **Evidencia:** `{report['evidencia']}`",
        f"- **Fecha (UTC):** `{report['fecha_auditoria_utc']}`",
        f"- **Dictamen técnico:** **{report['dictamen']}**",
        "",
        "## 1. Equipo Cliente",
        f"- **Host:** `{equipo['hostname']}` ({equipo['arquitectura']})",
        f"- **Núcleos lógicos:** {equipo['nucleos_logicos']}",
        f"- **Espacio libre en disco:** {equipo['disco_libre_gb']} GB",
        "",
        "## 2. Verificación de los 4 Pilares WIMA",
        "| Pilar | Estado | Detalle observado |",
        "|---|---|---|",
        f"| **W — Windows** | {'Disponible' if pilares['W_Windows']['disponible'] else 'No disponible'} | {pilares['W_Windows']['detalle']} |",
        f"| **I — IIS / IIS Express** | {'Disponible' if pilares['I_IIS']['disponible'] else 'No disponible'} | IIS Express: `{pilares['I_IIS']['iis_express_ruta']}` · wwwroot: `{pilares['I_IIS']['inetpub_wwwroot_existe']}` |",
        f"| **M — MS SQL Server** | {'Disponible' if pilares['M_MS_SQL_Server']['disponible'] else 'No disponible'} | SQL2022: `{pilares['M_MS_SQL_Server']['carpeta_sql2022']}` · sqlcmd: `{pilares['M_MS_SQL_Server']['sqlcmd_ruta']}` |",
        f"| **A — ASP.NET / .NET** | {'Disponible' if pilares['A_ASP_NET']['disponible'] else 'No disponible'} | .NET SDK `{pilares['A_ASP_NET']['dotnet_sdk']}` |",
        "",
        "## 3. Integridad del Producto de Prueba (`app_wima_landing/`)",
        "| Archivo | Estado |",
        "|---|---|",
    ]
    for rel, ok in archivos.items():
        lines.append(f"| `{rel}` | {'OK' if ok else 'FALTANTE'} |")

    lines.extend([
        "",
        f"- **`web.config` XML válido:** `{report['integridad_plantilla']['web_config'].get('xml_valido')}`",
    ])

    md_path.write_text("\n".join(lines) + "\n", encoding="utf-8")
    return json_path, md_path


if __name__ == "__main__":
    data = audit_environment()
    jp, mp = write_reports(data)
    print(f"Dictamen: {data['dictamen']}")
    print(f"JSON: {jp}")
    print(f"MD:   {mp}")
