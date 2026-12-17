"""Tests del importador. Engram se sustituye por un doble: no se guarda nada de verdad.

    python test_importar_memorias.py
"""
import contextlib
import io
import os
import pathlib
import subprocess
import sys
import tempfile
import unittest
from unittest import mock

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import importar_memorias as im  # noqa: E402

MEMORIA = """---
name: tests-con-cada-cambio
description: "Cada cambio lleva sus tests"
metadata:
  type: feedback
---

Cuerpo de la memoria.
"""


class Importar(unittest.TestCase):
    def importar(self, ficheros):
        with tempfile.TemporaryDirectory() as carpeta:
            for nombre, texto in ficheros.items():
                (pathlib.Path(carpeta) / nombre).write_text(texto, encoding="utf-8")
            salida = io.StringIO()
            hecho = subprocess.CompletedProcess([], 0, "", "")
            with mock.patch.object(im.subprocess, "run", return_value=hecho) as run, \
                    contextlib.redirect_stdout(salida):
                im.main(carpeta, "miproyecto")
        return [c.args[0] for c in run.call_args_list], salida.getvalue()

    def test_guarda_titulo_tipo_proyecto_y_clave(self):
        ordenes, salida = self.importar({"tests.md": MEMORIA, "MEMORY.md": "- índice"})
        self.assertEqual(len(ordenes), 1)
        self.assertEqual(ordenes[0][1:3], ["save", "Cada cambio lleva sus tests"])
        self.assertIn("Cuerpo de la memoria.", ordenes[0][3])
        self.assertEqual(ordenes[0][4:], ["--type", "policy", "--project", "miproyecto",
                                          "--topic", "tests-con-cada-cambio"])
        self.assertIn("Cargadas 1, fallos 0", salida)

    def test_avisa_si_falta_el_frontmatter(self):
        ordenes, salida = self.importar({"suelta.md": "Sin cabecera"})
        self.assertEqual(ordenes, [])
        self.assertIn("SIN FRONTMATTER: suelta.md", salida)


if __name__ == "__main__":
    unittest.main(verbosity=2)
