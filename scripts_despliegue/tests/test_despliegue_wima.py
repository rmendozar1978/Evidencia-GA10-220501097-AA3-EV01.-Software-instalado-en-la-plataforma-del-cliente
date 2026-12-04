#!/usr/bin/env python3
"""Pruebas automatizadas del despliegue local WIMA y plantilla HTML5 Switch."""

import sys
import unittest
import xml.etree.ElementTree as ET
from pathlib import Path

SCRIPTS_DIR = Path(__file__).resolve().parents[1]
BASE_DIR = SCRIPTS_DIR.parent
APP_DIR = BASE_DIR / "app_wima_landing"

sys.path.insert(0, str(SCRIPTS_DIR))
import verificar_entorno_wima as auditor  # noqa: E402


class TestDespliegueWima(unittest.TestCase):
    def test_archivos_plantilla_existen(self) -> None:
        esperados = [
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
        for rel in esperados:
            self.assertTrue((APP_DIR / rel).is_file(), f"Falta el archivo requerido: {rel}")

    def test_index_html_estructura_basica(self) -> None:
        html = (APP_DIR / "index.html").read_text(encoding="utf-8")
        self.assertIn("<!DOCTYPE html>", html)
        self.assertIn('href="css/styles.css"', html)
        self.assertIn('src="js/main.js"', html)
        self.assertIn('id="themeToggle"', html)
        self.assertIn('id="contactForm"', html)
        self.assertIn("GA10-220501097-AA3-EV01", html)

    def test_web_config_xml_valido_y_reglas(self) -> None:
        tree = ET.parse(APP_DIR / "web.config")
        root = tree.getroot()
        self.assertEqual(root.tag, "configuration")
        self.assertIsNotNone(root.find(".//defaultDocument"))
        self.assertIsNotNone(root.find(".//httpErrors"))
        self.assertIsNotNone(root.find(".//customHeaders"))

    def test_sql_server_script_contiene_tabla(self) -> None:
        sql = (APP_DIR / "sql/schema_wima_sqlserver.sql").read_text(encoding="utf-8")
        self.assertIn("CREATE DATABASE WimaLandingDB", sql)
        self.assertIn("dbo.SolicitudesDespliegue", sql)

    def test_auditor_wima_retorna_apto(self) -> None:
        report = auditor.audit_environment()
        self.assertEqual(report["dictamen"], "APTO PARA DESPLIEGUE WIMA")
        self.assertTrue(report["pilares_wima"]["W_Windows"]["disponible"])
        self.assertTrue(report["pilares_wima"]["I_IIS"]["disponible"])
        self.assertTrue(report["pilares_wima"]["M_MS_SQL_Server"]["disponible"])
        self.assertTrue(report["pilares_wima"]["A_ASP_NET"]["disponible"])


if __name__ == "__main__":
    unittest.main(verbosity=2)
