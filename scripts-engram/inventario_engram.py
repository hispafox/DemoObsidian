"""Inventario de Engram en esta máquina, de solo lectura: la base, el MCP de cada carpeta y lo que tiene
montado cada repositorio.

    python inventario_engram.py <carpeta_de_repositorios> [otra_carpeta ...]

Mira la máquina entera, así que enseña los nombres de todos los proyectos.
"""
import json
import pathlib
import sqlite3
import sys

HOME = pathlib.Path.home()
BASE = HOME / ".engram" / "engram.db"


def proyectos(base):
    """(proyecto, memorias, personales, fijadas, última) de cada proyecto, sin las borradas."""
    con = sqlite3.connect(f"file:{pathlib.Path(base).as_posix()}?mode=ro", uri=True)
    try:
        columnas = [c[1] for c in con.execute("PRAGMA table_info(observations)")]
        fecha = "MAX(created_at)" if "created_at" in columnas else "''"
        return con.execute(f"""
            SELECT project, COUNT(*), SUM(scope = 'personal'), SUM(COALESCE(pinned, 0)), {fecha}
            FROM observations WHERE deleted_at IS NULL
            GROUP BY project ORDER BY COUNT(*) DESC""").fetchall()
    finally:
        con.close()


def mcp_por_carpeta(config):
    """{carpeta: proyecto} de cada MCP engram registrado en ~/.claude.json."""
    resultado = {}
    for ruta, datos in (config.get("projects") or {}).items():
        mcp = (datos.get("mcpServers") or {}).get("engram")
        if mcp:
            args = mcp.get("args", [])
            proyecto = next((a.split("=", 1)[1] for a in args if a.startswith("--project=")), None)
            if proyecto is None and "--project" in args:
                proyecto = args[args.index("--project") + 1]
            resultado[ruta] = proyecto
    return resultado


def lee(fichero):
    try:
        return fichero.read_text(encoding="utf-8", errors="replace")
    except OSError:
        return ""


def partes(repo):
    """Qué partes de Engram tiene un repositorio, una a una."""
    return {
        "scripts": (repo / ".claude/engram/buscar_memoria.py").exists(),
        "tests": (repo / ".claude/engram/test_buscar_memoria.py").exists(),
        "hook": "buscar_memoria" in lee(repo / ".claude/settings.local.json") + lee(repo / ".claude/settings.json"),
        "pre-commit": "engram" in lee(repo / ".git/hooks/pre-commit").lower(),
        "config.json": (repo / ".engram/config.json").exists(),
        "copia": (repo / ".engram/manifest.json").exists(),
        "memoria": (repo / ".claude/skills/memoria/SKILL.md").exists(),
        "abrir": (repo / ".claude/skills/abrir/SKILL.md").exists(),
        "cerrar": (repo / ".claude/skills/cerrar/SKILL.md").exists(),
        "CLAUDE.md": "engram" in lee(repo / "CLAUDE.md").lower(),
    }


def repositorios(carpetas_de_repos, carpetas_sueltas):
    """Las subcarpetas de cada carpeta de repos y las carpetas sueltas que existan, sin repetir."""
    candidatos = set()
    for base in carpetas_de_repos:
        if base.exists():
            candidatos.update(p for p in base.iterdir() if p.is_dir())
    for ruta in carpetas_sueltas:
        p = pathlib.Path(ruta)
        if p.is_dir():
            candidatos.add(p)
    return sorted(candidatos, key=lambda p: str(p).lower())


def main(carpetas_de_repos):
    print("== Proyectos en la base (sin borradas) ==")
    for proyecto, total, personales, fijadas, ultima in proyectos(BASE):
        print(f"{str(proyecto):28} {total:4} memorias  {personales:3} personales  {fijadas:2} fijadas  última {ultima}")

    config = json.loads((HOME / ".claude.json").read_text(encoding="utf-8"))
    print("\n== MCP engram registrado por carpeta (~/.claude.json) ==")
    for ruta, proyecto in sorted(mcp_por_carpeta(config).items()):
        print(f"{ruta:45} --project {proyecto}")
    print("MCP engram global:", bool((config.get("mcpServers") or {}).get("engram")))

    print("\n== Qué tiene montado cada repositorio ==")
    for repo in repositorios(carpetas_de_repos, config.get("projects") or {}):
        p = partes(repo)
        if any(p.values()):
            print(f"{str(repo):45} " + "  ".join(f"{k}:{'sí' if v else 'no'}" for k, v in p.items()))


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    main([pathlib.Path(c) for c in sys.argv[1:]])
