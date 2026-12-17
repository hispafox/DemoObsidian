"""Genera un panel HTML para ver las memorias de Engram de este proyecto.

    python panel.py

Escribe .engram/panel.html, que se abre con doble clic, sin servidor ni conexión. Es una foto del
momento: para ver memorias nuevas se vuelve a ejecutar. Lee la base en modo solo lectura.
El panel lleva las memorias dentro: .engram/ tiene que estar en .gitignore.
"""
import datetime
import json
import os
import sqlite3
import subprocess
import sys

from buscar_memoria import DB, proyecto

AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.normpath(subprocess.run(["git", "rev-parse", "--show-toplevel"], cwd=AQUI, capture_output=True,
                                       text=True, encoding="utf-8", check=True).stdout.strip())
PLANTILLA = os.path.join(AQUI, "panel_plantilla.html")
SALIDA = os.path.join(RAIZ, ".engram", "panel.html")


def a_iso(fecha):
    """Engram guarda las fechas en UTC y sin zona; con la Z el navegador las pasa a hora local."""
    return fecha.replace(" ", "T") + "Z" if fecha else None


def grupo(topic_key):
    for prefijo in ("consulta", "handoff"):
        if (topic_key or "").startswith(prefijo + "/"):
            return prefijo
    return "trabajo"


def cargar(proy, db=DB):
    con = sqlite3.connect(f"file:{db}?mode=ro", uri=True)
    try:
        filas = con.execute(
            "SELECT id, type, title, content, topic_key, pinned, created_at, updated_at "
            "FROM observations WHERE project = ? AND deleted_at IS NULL "
            "ORDER BY updated_at DESC, id DESC", (proy,)).fetchall()
    finally:
        con.close()
    return [{"id": i, "tipo": t, "titulo": ti, "contenido": c, "clave": k or "", "grupo": grupo(k),
             "fijada": bool(f), "creada": a_iso(cr), "actualizada": a_iso(ac)}
            for i, t, ti, c, k, f, cr, ac in filas]


def generar(memorias, vault, plantilla=PLANTILLA):
    datos = {"vault": vault, "memorias": memorias,
             "generado": datetime.datetime.now(datetime.timezone.utc).isoformat(timespec="seconds")}
    # Con «<» escapado, una memoria que contenga «</script>» no puede cerrar el bloque de datos.
    texto = json.dumps(datos, ensure_ascii=False).replace("<", "\\u003c")
    with open(plantilla, encoding="utf-8") as f:
        return f.read().replace("__DATOS__", texto)


def main():
    memorias = cargar(proyecto(RAIZ))
    os.makedirs(os.path.dirname(SALIDA), exist_ok=True)
    with open(SALIDA, "w", encoding="utf-8") as f:
        f.write(generar(memorias, os.path.basename(RAIZ)))
    print(f"{len(memorias)} memorias en {SALIDA}")


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    main()
