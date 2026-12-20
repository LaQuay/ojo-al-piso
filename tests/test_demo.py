import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


class DemoTests(unittest.TestCase):
    def test_only_public_example_with_screen_banner_is_published(self):
        with tempfile.TemporaryDirectory() as folder:
            site = Path(folder) / "demo"
            command = [sys.executable, str(ROOT / "scripts/build-demo.py"), str(site)]
            subprocess.run(command, check=True)
            self.assertEqual(list(site.iterdir()), [site / "index.html"])
            page = (site / "index.html").read_text(encoding="utf-8")
            original = (ROOT / "examples/ejemplo-informe.html").read_text(encoding="utf-8")
            self.assertIn('<main>\n<aside class="screen"', page)
            self.assertIn("Cómo instalar la skill", page)
            self.assertEqual(page[:page.index("\n<aside")] + page.split("</aside>", 1)[1], original)
