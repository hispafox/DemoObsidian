"""Tests del hook de Engram. Las memorias de ejemplo son inventadas.

    python .claude/engram/test_buscar_memoria.py
"""
import os
import sqlite3
import subprocess
import sys
import tempfile
import unittest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import buscar_memoria as bm  # noqa: E402

EJEMPLO = [
    {"id": 1, "type": "decision", "topic_key": "precios-mouser",
     "title": "Los precios de Mouser se revisan cada trimestre"},
    {"id": 2, "type": "policy", "topic_key": "originales-excel",
     "title": "Los originales de Excel se leen y no se modifican"},
    {"id": 3, "type": "decision", "topic_key": "memorias-en-local",
     "title": "Las memorias de Engram se quedan en local porque el repositorio es público"},
    {"id": 4, "type": "policy", "topic_key": "handoff",
     "title": "El handoff se escribe al acabar la conversación"},
]


def ids(mensaje, memorias=EJEMPLO):
    return [m["id"] for _, m in bm.puntuar(mensaje, memorias)]


class Filtro(unittest.TestCase):
    def test_palabras_quita_tildes_y_vacias(self):
        self.assertEqual(bm.palabras("¿Qué tal el catálogo de Mouser?"), ["catalogo", "mouser"])

    def test_trae_la_que_toca(self):
        for mensaje, esperado in [("¿qué acordamos de Mouser?", 1),
                                  ("¿puedo corregir el Excel?", 2),
                                  ("¿subimos lo de Engram?", 3)]:
            with self.subTest(mensaje=mensaje):
                self.assertEqual(ids(mensaje), [esperado])

    def test_no_trae_nada(self):
        for mensaje in ["qué tal el tiempo", "Sí, adelante.", "ya lo veo, gracias"]:
            with self.subTest(mensaje=mensaje):
                self.assertEqual(ids(mensaje), [])

    def test_como_mucho_tres(self):
        muchas = [dict(m, id=i) for i, m in enumerate(EJEMPLO * 3)]
        self.assertEqual(len(ids("precios de Mouser, Excel y Engram", muchas)), bm.MAXIMO)

    def test_fijada_sale_con_una_palabra_corriente(self):
        self.assertEqual(ids("¿cómo hacemos el handoff?"), [])
        fijadas = [dict(m, pinned=m["id"] == 4) for m in EJEMPLO]
        self.assertEqual(ids("¿cómo hacemos el handoff?", fijadas), [4])


class Ambito(unittest.TestCase):
    def test_solo_las_del_proyecto(self):
        with tempfile.TemporaryDirectory() as carpeta:
            db = os.path.join(carpeta, "engram.db")
            con = sqlite3.connect(db)
            con.execute("CREATE TABLE observations (id INTEGER, type TEXT, title TEXT, topic_key TEXT, "
                        "scope TEXT, project TEXT, deleted_at TEXT, pinned INTEGER)")
            con.executemany("INSERT INTO observations VALUES (?,?,?,?,?,?,?,?)", [
                (1, "decision", "Del proyecto", "a", "project", "demoobsidian", None, 0),
                (2, "decision", "De otro proyecto", "b", "project", "otro", None, 0),
                (3, "decision", "Personal de otro proyecto", "c", "personal", "otro", None, 1),
                (4, "decision", "Borrada", "d", "project", "demoobsidian", "2026-01-01", 0),
            ])
            con.commit()
            con.close()
            self.assertEqual([m["id"] for m in bm.cargar_memorias("demoobsidian", db=db)], [1])

    def test_proyecto_en_minusculas(self):
        with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as base:
            raiz = os.path.join(base, "DemoObsidian")
            os.makedirs(os.path.join(raiz, "proyectos"))
            subprocess.run(["git", "init", "-q", raiz], check=True)
            self.assertEqual(bm.proyecto(os.path.join(raiz, "proyectos")), "demoobsidian")


@unittest.skipUnless(os.path.exists(bm.DB), "Engram no está instalado en esta máquina")
class BaseReal(unittest.TestCase):
    def test_se_puede_leer(self):
        """Falla si una versión nueva de Engram cambia las tablas; el hook lo callaría."""
        bm.cargar_memorias("demoobsidian")


if __name__ == "__main__":
    unittest.main(verbosity=2)
