"""Confere o que quebra em silêncio: versões diferentes nos manifestos e links internos errados."""

import json
import re
import subprocess
import unittest
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
LINK = re.compile(r"\]\((?!https?://|#|mailto:)([^)#\s]+)")


def documentos() -> list[Path]:
    saida = subprocess.run(["git", "ls-files", "*.md"], cwd=RAIZ, capture_output=True, text=True, check=True)
    return [RAIZ / linha for linha in saida.stdout.splitlines()]


class Repositorio(unittest.TestCase):
    def test_manifestos_dizem_a_mesma_coisa(self):
        claude, antigravity = (
            json.loads((RAIZ / pasta / "plugin.json").read_text(encoding="utf-8"))
            for pasta in (".claude-plugin", ".antigravity-plugin")
        )
        for campo in ("name", "version", "license", "repository"):
            self.assertEqual(claude[campo], antigravity[campo], campo)
        self.assertIn(f"## {claude['version']}\n", (RAIZ / "CHANGELOG.md").read_text(encoding="utf-8"))

    def test_links_internos_existem(self):
        arquivos = documentos()
        self.assertTrue(arquivos)
        quebrados = [
            f"{arquivo.relative_to(RAIZ)}: {destino}"
            for arquivo in arquivos
            for destino in LINK.findall(arquivo.read_text(encoding="utf-8"))
            if not (arquivo.parent / destino).exists()
        ]
        self.assertEqual(quebrados, [])


if __name__ == "__main__":
    unittest.main()
