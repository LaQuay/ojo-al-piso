import base64
import importlib.util
import json
import tempfile
import unittest
from contextlib import redirect_stderr
from io import StringIO
from pathlib import Path
from unittest.mock import patch

ROOT = Path(__file__).resolve().parent.parent
spec = importlib.util.spec_from_file_location("report", ROOT / "scripts" / "generate-report.py")
report = importlib.util.module_from_spec(spec)
spec.loader.exec_module(report)


class ReportTests(unittest.TestCase):
    def setUp(self):
        self.data = {"id": "piso-1", "titulo": "Piso", "fecha": "2026-12-20"}

    def test_minimal_and_all_fields(self):
        report.validate(self.data)
        self.data.update(
            {
                "idioma": "ca",
                "ubicacion": "Barcelona",
                "conclusion": "Sí",
                "resumen": "Resumen",
                "notas": "Notas",
                "datos": [{"etiqueta": "Precio", "valor": "100", "estado": "estimado"}],
                "riesgos": [
                    {"nivel": "alto", "titulo": "Riesgo", "detalle": "Detalle", "accion": "Revisar"}
                ],
                "secciones": [{"titulo": "Sección", "puntos": ["Punto"]}],
                "tareas": [
                    {
                        "id": "visita",
                        "grupo": "Compra",
                        "texto": "Visitar",
                        "estado": "bien",
                        "nota": "Hecho",
                    }
                ],
                "fuentes": [{"titulo": "Fuente", "url": "https://example.org/"}],
                "imagenes": [
                    {
                        "src": "data:image/png;base64,"
                        + base64.b64encode(b"\x89PNG\r\n\x1a\ncontenido").decode(),
                        "descripcion": "Plano",
                    }
                ],
            }
        )
        report.validate(self.data)

    def test_invalid_values(self):
        cases = [
            {"fecha": "2026-02-29"},
            {"id": "../piso"},
            {"idioma": "fr"},
            {"extra": "x"},
            {"fuentes": [{"titulo": "x", "url": "javascript:alert(1)"}]},
            {"fuentes": [{"titulo": "x", "url": "https://example.org\\@evil.org"}]},
            {"imagenes": [{"src": "data:image/png;base64,SG9sYQ==", "descripcion": "x"}]},
            {
                "tareas": [
                    {"id": "a", "grupo": "g", "texto": "t"},
                    {"id": "a", "grupo": "g", "texto": "t"},
                ]
            },
        ]
        for change in cases:
            with self.subTest(change=change), self.assertRaises(ValueError):
                report.validate({**self.data, **change})

    def test_script_injection_is_inert_and_round_trips(self):
        self.data["titulo"] = '</script><script>alert("x")</script>&'
        output = report.render(
            self.data, '<script id="report-data" type="application/json">__REPORT_JSON__</script>'
        )
        self.assertEqual(output.count("</script>"), 1)
        parser = report.ReportDataParser()
        parser.feed(output)
        self.assertEqual(json.loads(parser.blocks[0]), self.data)

    def test_update_only_matching_report_and_task_ids(self):
        old = {
            **self.data,
            "notas": "guardadas",
            "tareas": [
                {"id": "a", "grupo": "g", "texto": "viejo", "estado": "problema", "nota": "nota"}
            ],
        }
        new = {
            **self.data,
            "tareas": [
                {"id": "a", "grupo": "nuevo", "texto": "nuevo"},
                {"id": "b", "grupo": "g", "texto": "t"},
            ],
        }
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "copia.html"
            path.write_text(
                report.render(
                    old, '<script id="report-data" type="application/json">__REPORT_JSON__</script>'
                ),
                encoding="utf-8",
            )
            report.update_from_copy(new, path)
            self.assertEqual(new["notas"], "guardadas")
            self.assertEqual(
                new["tareas"][0],
                {
                    "id": "a",
                    "grupo": "nuevo",
                    "texto": "nuevo",
                    "estado": "problema",
                    "nota": "nota",
                },
            )
            self.assertNotIn("estado", new["tareas"][1])
            with self.assertRaises(ValueError):
                report.update_from_copy({**self.data, "id": "otro"}, path)

    def test_marker_count(self):
        for template in ("", "__REPORT_JSON____REPORT_JSON__"):
            with self.assertRaises(ValueError):
                report.render(self.data, template)

    def test_visit_layout_and_section_styles(self):
        section = {"titulo": "Visita", "puntos": ["Probar el acceso"]}
        for layout in ("visita", "compacto"):
            for style in ("pagina", "consejos"):
                report.validate(dict(self.data, formato=layout, secciones=[dict(section, estilo=style)]))
        with self.assertRaises(ValueError):
            report.validate(dict(self.data, formato="otro"))
        with self.assertRaises(ValueError):
            report.validate(dict(self.data, secciones=[dict(section, estilo="otro")]))

    def test_examples_are_reproducible(self):
        examples = ROOT / "examples"
        for data, html in (("ejemplo-datos", "ejemplo-informe"), ("parcial", "parcial")):
            with self.subTest(data=data), tempfile.TemporaryDirectory() as folder:
                output = Path(folder) / "informe.html"
                self.assertEqual(report.main([str(examples / (data + ".json")), str(output)]), 0)
                self.assertEqual(
                    output.read_text("utf-8"), (examples / (html + ".html")).read_text("utf-8")
                )

    def test_reject_unsafe_and_incomplete_input(self):
        for url in (
            "file:///etc/passwd",
            "https://usuario@example.org",
            "https://",
            "data:text/html,x",
            "https://example.org:90909/",
        ):
            with self.subTest(url=url), self.assertRaises(ValueError):
                report.validate({**self.data, "fuentes": [{"titulo": "Fuente", "url": url}]})
        for item in (
            {"titulo": "   "},
            {"id": "a\n"},
            {"secciones": [{"titulo": "Vacía", "puntos": []}]},
            {"imagenes": [{"src": "file:///foto.jpg", "descripcion": "Foto"}]},
        ):
            with self.subTest(item=item), self.assertRaises(ValueError):
                report.validate({**self.data, **item})

    def test_no_browser_preserves_html_and_does_not_overwrite(self):
        with (
            tempfile.TemporaryDirectory() as folder,
            patch.object(report, "find_browser", return_value=None),
            redirect_stderr(StringIO()),
        ):
            html = Path(folder) / "informe.html"
            pdf = html.with_suffix(".pdf")
            args = [str(ROOT / "examples/parcial.json"), str(html), "--pdf", str(pdf)]
            self.assertEqual(report.main(args), 0)
            self.assertTrue(html.exists())
            self.assertFalse(pdf.exists())
            self.assertEqual(report.main(args), 1)

    def test_example_mortgage_against_monthly_balance(self):
        example = json.loads((ROOT / "examples/ejemplo-datos.json").read_text("utf-8"))
        detail = " ".join(point for section in example["secciones"] for point in section["puntos"])
        loan = 228000 * 0.8
        rate = 0.03 / 12
        months = 25 * 12
        payment = round(loan * rate / (1 - (1 + rate) ** -months), 2)
        self.assertIn(f"{payment:.2f}".replace(".", ",") + " €", detail)
        balance = loan
        for _ in range(months):
            balance += balance * rate - payment
        self.assertLess(abs(balance), 1)


if __name__ == "__main__":
    unittest.main()
