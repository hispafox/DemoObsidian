"""Carga en Engram las memorias de Claude Code de un repositorio.

Uso: python importar_memorias.py <carpeta_memoria> <proyecto>
Cada fichero .md (salvo MEMORY.md) se guarda como una observación. El topic es
el `name` del frontmatter, así que volver a ejecutarlo actualiza en vez de duplicar.
"""
import os
import pathlib
import re
import subprocess
import sys

ENGRAM = os.path.join(os.path.expanduser("~"), ".engram", "bin", "engram.exe")
# Sin esto, Engram consulta GitHub buscando versiones nuevas en cada ejecución.
ENTORNO = {**os.environ, "ENGRAM_NO_UPDATE_CHECK": "1"}
TIPOS = {"feedback": "policy", "project": "decision", "reference": "discovery", "user": "preference"}


def leer(fichero: pathlib.Path):
    texto = fichero.read_text(encoding="utf-8")
    m = re.match(r"^---\n(.*?)\n---\n(.*)$", texto, re.S)
    if not m:
        return None
    cabecera, cuerpo = m.groups()

    def campo(clave):
        c = re.search(rf"^\s*{clave}:\s*(.+)$", cabecera, re.M)
        return c.group(1).strip().strip('"').strip("'") if c else ""

    return campo("name"), campo("description"), campo("type"), cuerpo.strip()


def main(carpeta, proyecto):
    ok = fallos = 0
    for f in sorted(pathlib.Path(carpeta).glob("*.md")):
        if f.name == "MEMORY.md":
            continue
        datos = leer(f)
        if not datos:
            print(f"SIN FRONTMATTER: {f.name}")
            fallos += 1
            continue
        nombre, descripcion, tipo, cuerpo = datos
        contenido = f"{descripcion}\n\n{cuerpo}\n\n(Memoria de Claude Code: {f.name})"
        r = subprocess.run(
            [ENGRAM, "save", descripcion or nombre, contenido,
             "--type", TIPOS.get(tipo, "decision"), "--project", proyecto, "--topic", nombre or f.stem],
            capture_output=True, text=True, encoding="utf-8", env=ENTORNO)
        if r.returncode == 0:
            ok += 1
        else:
            fallos += 1
            print(f"FALLO {f.name}: {r.stderr.strip()}")
    print(f"Cargadas {ok}, fallos {fallos}")


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
