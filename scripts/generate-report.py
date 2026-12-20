#!/usr/bin/env python3
"""Genera un informe autónomo a partir de datos JSON validados."""

import argparse
import base64
import datetime
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlsplit

ROOT = Path(__file__).resolve().parent.parent
TEMPLATE = ROOT / "assets" / "report-template.html"
SCHEMA = json.loads((ROOT / "assets" / "report-schema.json").read_text(encoding="utf-8"))


def check_url(value, where):
    if any(ord(c) <= 32 or ord(c) == 127 for c in value) or "\\" in value:
        raise ValueError(f"{where}: URL no válida")
    parsed = urlsplit(value)
    if not parsed.hostname or parsed.username is not None:
        raise ValueError(f"{where}: indique un servidor sin credenciales")
    _ = parsed.port


def check_image(value, where):
    prefix, data = value.split(",", 1)
    raw = base64.b64decode(data, validate=True)
    signature = b"\x89PNG\r\n\x1a\n" if prefix == "data:image/png;base64" else b"\xff\xd8\xff"
    if not raw.startswith(signature):
        raise ValueError(f"{where}: la firma no coincide con el tipo de imagen")


def check_fields(value, spec, where):
    """Aplica solo las reglas que utiliza el esquema incluido en la plantilla."""
    kind = spec["type"]
    if not isinstance(value, {"array": list, "object": dict, "string": str}[kind]):
        raise TypeError(f"{where}: tipo incorrecto, se esperaba {kind}")
    if kind == "object":
        missing = set(spec["required"]) - value.keys()
        extra = value.keys() - spec["properties"].keys()
        if missing or extra:
            raise ValueError(
                f"{where}: campos ausentes {sorted(missing)} o desconocidos {sorted(extra)}"
            )
        for key, child in value.items():
            check_fields(child, spec["properties"][key], f"{where}.{key}")
        return
    if kind == "array":
        if len(value) < spec.get("minItems", 0):
            raise ValueError(f"{where}: lista incompleta")
        for i, child in enumerate(value):
            check_fields(child, spec["items"], f"{where}[{i}]")
        return
    if "enum" in spec and value not in spec["enum"]:
        raise ValueError(f"{where}: valor no permitido")
    if "pattern" in spec and not re.search(spec["pattern"].replace("$", r"\Z"), value):
        raise ValueError(f"{where}: formato incorrecto")
    if spec.get("format") == "date":
        datetime.date.fromisoformat(value)
    if spec.get("format") == "uri":
        check_url(value, where)
    if where.endswith(".src"):
        check_image(value, where)


def validate(report):
    check_fields(report, SCHEMA, "informe")
    ids = [task["id"] for task in report.get("tareas", [])]
    if len(set(ids)) != len(ids):
        raise ValueError("Identificador de tarea duplicado")
    return report


class ReportDataParser(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=False)
        self.active = False
        self.blocks = []

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if (
            tag == "script"
            and attrs.get("id") == "report-data"
            and attrs.get("type") == "application/json"
        ):
            if self.active:
                raise ValueError("bloque report-data anidado")
            self.blocks.append("")
            self.active = True

    def handle_data(self, data):
        if self.active:
            self.blocks[-1] += data

    def handle_endtag(self, tag):
        if tag == "script" and self.active:
            self.active = False


def update_from_copy(report, path):
    parser = ReportDataParser()
    parser.feed(path.read_text(encoding="utf-8"))
    parser.close()
    if parser.active or len(parser.blocks) != 1:
        raise ValueError("la copia debe contener exactamente un bloque report-data completo")
    old = validate(json.loads(parser.blocks[0]))
    if old["id"] != report["id"]:
        raise ValueError("la copia pertenece a otro informe")
    if "notas" in old:
        report["notas"] = old["notas"]
    previous = {task["id"]: task for task in old.get("tareas", [])}
    for task in report.get("tareas", []):
        saved = previous.get(task["id"], {})
        for key in ("estado", "nota"):
            if key in saved:
                task[key] = saved[key]
    return validate(report)


def render(report, template):
    marker = "__REPORT_JSON__"
    if template.count(marker) != 1:
        raise ValueError("la plantilla debe contener exactamente un marcador __REPORT_JSON__")
    data = json.dumps(report, ensure_ascii=True, separators=(",", ":"), allow_nan=False)
    for char, escaped in (("<", "\\u003c"), (">", "\\u003e"), ("&", "\\u0026")):
        data = data.replace(char, escaped)
    return template.replace(marker, data)


def find_browser():
    if sys.platform == "win32":
        roots = ("PROGRAMFILES", "PROGRAMFILES(X86)", "LOCALAPPDATA")
        paths = (
            "Google/Chrome/Application/chrome.exe",
            "Microsoft/Edge/Application/msedge.exe",
            "Chromium/Application/chrome.exe",
        )
        for root in filter(None, map(os.getenv, roots)):
            for suffix in paths:
                candidate = Path(root) / suffix
                if candidate.is_file():
                    return str(candidate)
        return None
    if sys.platform == "darwin":
        for app in ("Google Chrome", "Chromium", "Microsoft Edge"):
            path = Path(f"/Applications/{app}.app/Contents/MacOS/{app}")
            if path.is_file():
                return str(path)
    for name in (
        "chromium",
        "chromium-browser",
        "google-chrome",
        "chrome",
        "msedge",
        "microsoft-edge",
    ):
        found = shutil.which(name)
        if found:
            return found
    return None


def print_pdf(html, output):
    browser = find_browser()
    if not browser:
        print("HTML generado. Para obtener el PDF, abre el HTML e imprime en A4.", file=sys.stderr)
        return
    # El perfil aislado evita reutilizar sesiones y extensiones del comprador.
    with tempfile.TemporaryDirectory() as folder:
        source = Path(folder) / "informe.html"
        pdf = Path(folder) / "informe.pdf"
        source.write_text(html, encoding="utf-8")
        result = subprocess.run(
            [
                browser,
                "--headless",
                "--no-first-run",
                "--disable-background-networking",
                f"--user-data-dir={folder}/profile",
                "--no-pdf-header-footer",
                f"--print-to-pdf={pdf}",
                source.as_uri(),
            ],
            timeout=60,
            check=False,
        )
        if result.returncode or not pdf.is_file() or not pdf.stat().st_size:
            raise ValueError("El HTML está listo, pero el navegador no generó el PDF.")
        with pdf.open("rb") as src, output.open("xb") as dest:
            shutil.copyfileobj(src, dest)


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("datos", type=Path)
    parser.add_argument("salida", type=Path)
    parser.add_argument("--pdf", type=Path)
    parser.add_argument("--actualizar", type=Path, metavar="COPIA.HTML")
    args = parser.parse_args(argv)
    try:
        protected = {args.datos.resolve(), TEMPLATE.resolve()}
        if args.actualizar:
            protected.add(args.actualizar.resolve())
        outputs = [args.salida] + ([args.pdf] if args.pdf else [])
        if len({path.resolve() for path in outputs}) != len(outputs) or any(
            path.resolve() in protected for path in outputs
        ):
            raise ValueError("las salidas deben ser distintas de las entradas y entre sí")
        if any(path.exists() for path in outputs):
            raise ValueError("la salida ya existe; indique otra ruta")
        report = validate(json.loads(args.datos.read_text(encoding="utf-8-sig")))
        if args.actualizar:
            update_from_copy(report, args.actualizar)
        html = render(report, TEMPLATE.read_text(encoding="utf-8"))
        with args.salida.open("x", encoding="utf-8") as output:
            output.write(html)
        if args.pdf:
            print_pdf(html, args.pdf)
        return 0
    except (OSError, ValueError, TypeError, subprocess.TimeoutExpired, RecursionError) as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())
