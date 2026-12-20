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

    def test_update_requires_explicit_discard_and_keeps_original_date(self):
        old = {**self.data, "tareas": [
            {"id": "a", "grupo": "g", "texto": "t", "estado": "problema"},
            {"id": "b", "grupo": "g", "texto": "t", "nota": "fuga"},
        ]}
        new = {**self.data, "fecha": "2026-12-21", "conclusion": "Nueva"}
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "copia.html"
            path.write_text(report.render(old, '<script id="report-data" type="application/json">__REPORT_JSON__</script>'), encoding="utf-8")
            for discarded in ((), ("a",), ("a", "b", "desconocida")):
                with self.subTest(discarded=discarded), self.assertRaises(ValueError):
                    report.update_from_copy(new, path, discarded)
                self.assertEqual(new["fecha"], "2026-12-21")
            report.update_from_copy(new, path, ("a", "b"))
            self.assertEqual(new["fecha"], old["fecha"])
            self.assertEqual(new["conclusion"], "Nueva")
            self.assertNotIn("revision", new)

    def test_update_rejects_conflicting_notes_and_states(self):
        task = {"id": "a", "grupo": "g", "texto": "t", "estado": "problema", "nota": "antigua"}
        old = {**self.data, "notas": "anterior", "tareas": [task]}
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "copia.html"
            path.write_text(report.render(old, '<script id="report-data" type="application/json">__REPORT_JSON__</script>'), encoding="utf-8")
            for change in (
                {"notas": "nueva"},
                {"tareas": [{**task, "nota": "nueva"}]},
                {"tareas": [{**task, "estado": "bien"}]},
            ):
                new = {**self.data, **change}
                with self.subTest(change=change), self.assertRaisesRegex(ValueError, "conflicto"):
                    report.update_from_copy(new, path)
            new = {**self.data, "tareas": [{**task, "estado": "pendiente", "nota": ""}]}
            report.update_from_copy(new, path)
            self.assertEqual(new["tareas"][0], task)
            self.assertEqual(new["notas"], "anterior")

    def test_cleared_values_are_not_reinstated_from_stale_json(self):
        task = {"id": "a", "grupo": "g", "texto": "t"}
        saved = {**self.data, "notas": "", "tareas": [{**task, "nota": "", "estado": "pendiente"}]}
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "copia.html"
            path.write_text(report.render(saved, report.TEMPLATE.read_text("utf-8")), encoding="utf-8")
            for change in ({"notas": "privada"}, {"tareas": [{**task, "nota": "privada"}]},
                           {"tareas": [{**task, "estado": "problema"}]}):
                with self.subTest(change=change), self.assertRaisesRegex(ValueError, "conflicto"):
                    report.update_from_copy({**self.data, **change}, path)
            self.assertEqual(report.update_from_copy({**self.data, "tareas": [task]}, path), saved)

    def test_single_highlighted_cost(self):
        fact = {"etiqueta": "Compra", "valor": "100", "estado": "estimado", "destacado": "total"}
        report.validate({**self.data, "datos": [fact]})
        with self.assertRaisesRegex(ValueError, "destacar"):
            report.validate({**self.data, "datos": [fact, {**fact, "destacado": "subtotal"}]})

    def test_command_requires_each_discard_before_writing_html(self):
        old = {**self.data, "tareas": [
            {"id": "a", "grupo": "g", "texto": "t", "estado": "problema"},
            {"id": "b", "grupo": "g", "texto": "t", "nota": "fuga"},
        ]}
        with tempfile.TemporaryDirectory() as folder, redirect_stderr(StringIO()):
            directory = Path(folder)
            source, saved, output = (directory / name for name in ("datos.json", "copia.html", "salida.html"))
            source.write_text(json.dumps(self.data), encoding="utf-8")
            saved.write_text(report.render(old, '<script id="report-data" type="application/json">__REPORT_JSON__</script>'), encoding="utf-8")
            args = [str(source), str(output), "--actualizar", str(saved), "--descartar-tarea", "a"]
            self.assertEqual(report.main(args), 1)
            self.assertFalse(output.exists())
            self.assertEqual(report.main(args + ["--descartar-tarea", "b"]), 0)
            self.assertTrue(output.exists())

    def test_revision_is_explicit_and_validated(self):
        with tempfile.TemporaryDirectory() as folder:
            old = {**self.data, "fecha": "2026-12-17", "revision": "2026-12-19"}
            path = Path(folder) / "copia.html"
            path.write_text(report.render(old, '<script id="report-data" type="application/json">__REPORT_JSON__</script>'), encoding="utf-8")
            new = {**self.data, "revision": "2026-12-21"}
            report.update_from_copy(new, path)
            self.assertEqual(new["revision"], "2026-12-21")
            self.assertEqual(new["fecha"], old["fecha"])
            self.assertEqual(report.update_from_copy(self.data.copy(), path)["revision"], old["revision"])
            with self.assertRaises(ValueError):
                report.update_from_copy({**new, "revision": "2026-12-18"}, path)
            with self.assertRaises(ValueError):
                report.validate({**new, "revision": "2026-12-16"})
            with self.assertRaises(ValueError):
                report.validate({**new, "revision": "2026-02-29"})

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
            self.assertEqual(report.main(args), 2)
            self.assertTrue(html.exists())
            self.assertFalse(pdf.exists())
            self.assertEqual(report.main(args), 1)

    def test_interrupted_pdf_copy_preserves_html_and_allows_retry(self):
        def fake_browser(command, **kwargs):
            target = next(arg.split("=", 1)[1] for arg in command if arg.startswith("--print-to-pdf="))
            Path(target).write_bytes(b"%PDF-test")
            return report.subprocess.CompletedProcess(command, 0)

        def interrupt(src, dest):
            dest.write(src.read(4))
            raise OSError("escritura interrumpida")

        with (
            tempfile.TemporaryDirectory() as folder,
            patch.object(report, "find_browser", return_value="chrome"),
            patch.object(report.subprocess, "run", side_effect=fake_browser),
            redirect_stderr(StringIO()),
        ):
            html = Path(folder) / "informe.html"
            pdf = html.with_suffix(".pdf")
            args = [str(ROOT / "examples/parcial.json"), str(html), "--pdf", str(pdf)]
            with patch.object(report.shutil, "copyfileobj", side_effect=interrupt):
                self.assertEqual(report.main(args), 2)
            self.assertIn("report-data", html.read_text(encoding="utf-8"))
            self.assertFalse(pdf.exists())
            report.print_pdf("prueba", pdf)
            with self.assertRaises(FileExistsError):
                report.print_pdf("otra prueba", pdf)
            self.assertEqual(pdf.read_bytes(), b"%PDF-test")

    def test_pdf_failure_and_argument_errors_use_distinct_exit_codes(self):
        with tempfile.TemporaryDirectory() as folder, redirect_stderr(StringIO()) as errors:
            html = Path(folder) / "informe.html"
            pdf = html.with_suffix(".pdf")
            with patch.object(report, "print_pdf", side_effect=OSError("fallo")):
                self.assertEqual(report.main([str(ROOT / "examples/parcial.json"), str(html), "--pdf", str(pdf)]), 2)
            self.assertTrue(html.exists())
            self.assertIn("HTML generado", errors.getvalue())
            self.assertEqual(report.main([]), 1)
            self.assertEqual(report.main([str(ROOT / "examples/parcial.json"), str(html), "--descartar-tarea", "a"]), 1)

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
