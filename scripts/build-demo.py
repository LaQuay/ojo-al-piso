"""Prepara solo el ejemplo público para GitHub Pages."""

import sys
from pathlib import Path

EXAMPLE = Path(__file__).resolve().parents[1] / "examples" / "ejemplo-informe.html"
BANNER = """<aside class="screen" style="background:var(--tint);padding:.8rem 1rem;font-size:.92rem">
<strong>Informe de ejemplo.</strong> Prueba las comprobaciones y las notas con datos ficticios.
<div class="row" style="justify-content:flex-start;margin-top:.25rem">
<a href="https://github.com/LaQuay/ojo-al-piso" target="_blank" rel="noopener noreferrer">Ver en GitHub</a>
<a href="https://github.com/LaQuay/ojo-al-piso#instalación" target="_blank" rel="noopener noreferrer">Cómo instalar la skill</a>
</div>
</aside>"""


def build(destination):
    html = EXAMPLE.read_text(encoding="utf-8")
    if html.count("<main>") != 1:
        raise ValueError("No se encontró un único bloque principal en el ejemplo")
    # La descarga reconstruye el contenido de main sin la franja de la demo.
    destination.mkdir()
    (destination / "index.html").write_text(
        html.replace("<main>", "<main>\n" + BANNER), encoding="utf-8"
    )


if __name__ == "__main__":
    build(Path(sys.argv[1]))
