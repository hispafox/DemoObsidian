"""Tests del panel de memorias. Las memorias de ejemplo son inventadas.

    python .claude/engram/test_panel.py
"""
import json
import os
import re
import sqlite3
import subprocess
import sys
import tempfile
import unittest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import panel  # noqa: E402


def datos_de(html):
    return json.loads(re.search(r'<script id="datos"[^>]*>(.*?)</script>', html, re.S).group(1))


class Cargar(unittest.TestCase):
    def test_solo_las_del_proyecto_sin_borradas_y_recientes_primero(self):
        with tempfile.TemporaryDirectory() as carpeta:
            db = os.path.join(carpeta, "engram.db")
            con = sqlite3.connect(db)
            con.execute("CREATE TABLE observations (id INTEGER, type TEXT, title TEXT, content TEXT, topic_key TEXT, "
                        "pinned INTEGER, created_at TEXT, updated_at TEXT, project TEXT, deleted_at TEXT)")
            f1, f2 = "2026-01-01 10:00:00", "2026-01-02 10:00:00"
            con.executemany("INSERT INTO observations VALUES (?,?,?,?,?,?,?,?,?,?)", [
                (1, "decision", "Antigua", "a", None, 0, f1, f1, "demoobsidian", None),
                (2, "discovery", "Reciente", "b", "consulta/x", 1, f1, f2, "demoobsidian", None),
                (3, "decision", "De otro proyecto", "c", "c", 0, f1, f1, "otro", None),
                (4, "decision", "Borrada", "d", "d", 0, f1, f1, "demoobsidian", f2),
            ])
            con.commit()
            con.close()
            memorias = panel.cargar("demoobsidian", db=db)
        self.assertEqual([m["id"] for m in memorias], [2, 1])
        self.assertEqual(memorias[0]["actualizada"], "2026-01-02T10:00:00Z")
        self.assertEqual([m["grupo"] for m in memorias], ["consulta", "trabajo"])

    def test_grupo_handoff(self):
        self.assertEqual(panel.grupo("handoff/2026-12-17-x"), "handoff")


class Generar(unittest.TestCase):
    def test_el_contenido_llega_entero_y_no_cierra_el_script(self):
        memoria = {"id": 1, "contenido": 'ñ "comillas" \\ </script><script>alert(1)</script>'}
        html = panel.generar([memoria], "DemoObsidian")
        self.assertEqual(datos_de(html)["memorias"], [memoria])
        self.assertNotIn("<script>alert", html)

    def test_no_pide_nada_a_internet(self):
        self.assertNotRegex(panel.generar([], "DemoObsidian"), r"https?://")


class Privacidad(unittest.TestCase):
    def test_git_ignora_el_panel(self):
        r = subprocess.run(["git", "check-ignore", "-q", panel.SALIDA], cwd=panel.RAIZ)
        self.assertEqual(r.returncode, 0)


if __name__ == "__main__":
    unittest.main(verbosity=2)
