"""Tests del inventario de Engram.

    python test_inventario_engram.py

Casi todos trabajan con una base, un ~/.claude.json y repositorios de ejemplo en una carpeta temporal.
El último bloque lee la base real, sin escribir en ella, para comprobar que la consulta sigue valiendo
con la versión de Engram instalada; se salta si en la máquina no está Engram.
"""
import os
import pathlib
import sqlite3
import sys
import tempfile
import unittest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import inventario_engram as inv  # noqa: E402


def crea(repo, ficheros):
    for ruta, texto in ficheros.items():
        (repo / ruta).parent.mkdir(parents=True, exist_ok=True)
        (repo / ruta).write_text(texto, encoding="utf-8")


class Proyectos(unittest.TestCase):
    def test_cuenta_por_proyecto_sin_las_borradas(self):
        with tempfile.TemporaryDirectory() as tmp:
            base = pathlib.Path(tmp) / "engram.db"
            con = sqlite3.connect(base)
            con.execute("CREATE TABLE observations "
                        "(project TEXT, scope TEXT, pinned INTEGER, deleted_at TEXT, created_at TEXT)")
            con.executemany("INSERT INTO observations VALUES (?, ?, ?, ?, ?)", [
                ("proyecto-a", "project", 0, None, "2026-09-21"),
                ("proyecto-a", "personal", 1, None, "2026-09-26"),
                ("proyecto-a", "project", 0, "2026-09-25", "2026-09-22"),
                ("proyecto-b", "project", None, None, "2026-09-26"),
            ])
            con.commit()
            con.close()
            self.assertEqual(inv.proyectos(base), [
                ("proyecto-a", 2, 1, 1, "2026-09-26"),
                ("proyecto-b", 1, 0, 0, "2026-09-26"),
            ])


class Mcp(unittest.TestCase):
    def test_saca_el_proyecto_con_espacio_o_con_igual(self):
        config = {"projects": {
            "C:/repos/proyecto-a": {"mcpServers": {"engram": {"args": ["mcp", "--tools=agent", "--project", "proyecto-a"]}}},
            "C:/repos/Proyecto-B": {"mcpServers": {"engram": {"args": ["mcp", "--project=proyecto-b"]}}},
            "C:/repos/OtroMcp": {"mcpServers": {"otro": {"args": []}}},
            "C:/repos/SinMcp": {},
        }}
        self.assertEqual(inv.mcp_por_carpeta(config), {
            "C:/repos/proyecto-a": "proyecto-a",
            "C:/repos/Proyecto-B": "proyecto-b",
        })

    def test_sin_proyectos_devuelve_vacio(self):
        self.assertEqual(inv.mcp_por_carpeta({}), {})


class Partes(unittest.TestCase):
    def test_repositorio_con_todo_y_repositorio_sin_nada(self):
        with tempfile.TemporaryDirectory() as tmp:
            completo = pathlib.Path(tmp) / "completo"
            crea(completo, {
                ".claude/engram/buscar_memoria.py": "",
                ".claude/engram/test_buscar_memoria.py": "",
                ".claude/settings.local.json": '{"command": "python buscar_memoria.py"}',
                ".git/hooks/pre-commit": "ENGRAM_NO_UPDATE_CHECK=1 engram.exe sync",
                ".engram/config.json": '{"project_name": "completo"}',
                ".engram/manifest.json": "{}",
                ".claude/skills/memoria/SKILL.md": "",
                ".claude/skills/abrir/SKILL.md": "",
                ".claude/skills/cerrar/SKILL.md": "",
                "CLAUDE.md": "## Memoria de Claude: Engram",
            })
            vacio = pathlib.Path(tmp) / "vacio"
            vacio.mkdir()
            self.assertTrue(all(inv.partes(completo).values()))
            self.assertFalse(any(inv.partes(vacio).values()))

    def test_abrir_y_cerrar_se_miran_por_separado(self):
        with tempfile.TemporaryDirectory() as tmp:
            repo = pathlib.Path(tmp)
            crea(repo, {".claude/skills/abrir/SKILL.md": ""})
            p = inv.partes(repo)
            self.assertTrue(p["abrir"])
            self.assertFalse(p["cerrar"])

    def test_un_claude_md_sin_engram_no_cuenta(self):
        with tempfile.TemporaryDirectory() as tmp:
            repo = pathlib.Path(tmp)
            crea(repo, {"CLAUDE.md": "# Otro proyecto"})
            self.assertFalse(inv.partes(repo)["CLAUDE.md"])


class Repositorios(unittest.TestCase):
    def test_junta_carpetas_de_repos_y_sueltas_sin_repetir(self):
        with tempfile.TemporaryDirectory() as tmp:
            raiz = pathlib.Path(tmp)
            (raiz / "repos/B").mkdir(parents=True)
            (raiz / "repos/a").mkdir()
            (raiz / "repos/fichero.txt").write_text("", encoding="utf-8")
            (raiz / "otra/C").mkdir(parents=True)
            encontrados = inv.repositorios(
                [raiz / "repos", raiz / "no-existe"],
                [str(raiz / "otra/C"), str(raiz / "repos/a"), str(raiz / "borrada")])
            self.assertEqual([p.name for p in encontrados], ["C", "a", "B"])


@unittest.skipUnless(inv.BASE.exists(), "en esta máquina no está Engram")
class ConLaBaseReal(unittest.TestCase):
    def test_la_consulta_vale_con_la_version_instalada(self):
        inv.proyectos(inv.BASE)  # falla si una versión nueva cambia las tablas


if __name__ == "__main__":
    unittest.main()
