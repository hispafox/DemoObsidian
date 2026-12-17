"""Tests del hook de git pre-commit que exporta las memorias de Engram a .engram/.

    python test_pre_commit.py

Cada test monta un repositorio git temporal con el hook y una base de Engram temporal
(ENGRAM_DATA_DIR), así que no toca ni este repositorio ni la base de la máquina.
"""
import os
import shutil
import subprocess
import tempfile
import unittest

AQUI = os.path.dirname(os.path.abspath(__file__))
HOOK = os.path.join(AQUI, "pre-commit")
ENGRAM = os.path.join(os.path.expanduser("~"), ".engram", "bin", "engram.exe")


def git(repo, *args, entorno=None):
    return subprocess.run(["git", "-C", repo, *args], capture_output=True, text=True, encoding="utf-8",
                          env=entorno, check=True).stdout


def repositorio(base, nombre="proyectoprueba"):
    repo = os.path.join(base, nombre)
    os.makedirs(repo)
    git(repo, "init", "-q")
    git(repo, "config", "user.name", "Prueba")
    git(repo, "config", "user.email", "prueba@example.com")
    shutil.copy(HOOK, os.path.join(repo, ".git", "hooks", "pre-commit"))
    with open(os.path.join(repo, "nota.md"), "w", encoding="utf-8") as f:
        f.write("una nota\n")
    git(repo, "add", "nota.md")
    return repo


class FinalDeLinea(unittest.TestCase):
    def test_el_hook_va_en_lf(self):
        with open(HOOK, "rb") as f:
            self.assertNotIn(b"\r\n", f.read())


@unittest.skipUnless(os.path.exists(ENGRAM), "Engram no está instalado en esta máquina")
class ConEngram(unittest.TestCase):
    def test_exporta_las_memorias_y_las_mete_en_el_commit(self):
        with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as base:
            entorno = {**os.environ, "ENGRAM_DATA_DIR": os.path.join(base, "datos"), "ENGRAM_NO_UPDATE_CHECK": "1"}
            repo = repositorio(base)
            subprocess.run([ENGRAM, "save", "Una memoria de prueba", "contenido", "--project", "proyectoprueba",
                            "--topic", "prueba/una"], env=entorno, capture_output=True, check=True)
            git(repo, "commit", "-q", "-m", "prueba", entorno=entorno)
            en_el_commit = git(repo, "show", "--name-only", "--format=", "HEAD").split()
        self.assertIn(".engram/manifest.json", en_el_commit)
        self.assertTrue(any(f.startswith(".engram/chunks/") for f in en_el_commit))


class SinEngram(unittest.TestCase):
    def test_sin_engram_el_commit_sale_igual(self):
        with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as base:
            casa = os.path.join(base, "casa")
            os.makedirs(casa)
            # HOME sin .engram (y Engram no está en el PATH): el hook no lo encuentra y no hace nada.
            self.assertIsNone(shutil.which("engram"), "engram está en el PATH y el test no serviría")
            entorno = {**os.environ, "HOME": casa, "USERPROFILE": casa}
            repo = repositorio(base)
            git(repo, "commit", "-q", "-m", "prueba", entorno=entorno)
            en_el_commit = git(repo, "show", "--name-only", "--format=", "HEAD").split()
        self.assertEqual(en_el_commit, ["nota.md"])


if __name__ == "__main__":
    unittest.main(verbosity=2)
