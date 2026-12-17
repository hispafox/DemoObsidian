"""Hook Stop: al acabar cada respuesta, obliga a revisar si hay algo que guardar en Engram.

Si en el turno ya se ha guardado algo, no dice nada. Si no, frena el cierre una sola vez y pide la
revisión; decidir si hay algo que guardar le toca a Claude, según la skill memoria.
Nunca deja la sesión atascada: ante cualquier error sale en silencio con código 0.
"""
import json
import sys

GUARDAR = {"mcp__engram__mem_save", "mcp__engram__mem_update"}
MOTIVO = (
    "Revisión de memoria: en este turno no se ha guardado nada en Engram. Si hubo una decisión sobre cómo "
    "se trabaja, una preferencia o una consulta sobre los proyectos, guárdala ahora con mem_save según la "
    "skill memoria (proyecto demoobsidian) y di en una línea qué memoria has guardado. Si no hay nada que "
    "guardar, dilo en una línea corta. No repitas la respuesta anterior."
)


def es_mensaje_de_persona(linea):
    """Los resultados de herramientas y los textos que mete Claude Code también van como «user»."""
    if linea.get("type") != "user" or linea.get("isMeta") or linea.get("isSidechain"):
        return False
    if "origin" in linea:
        return (linea["origin"] or {}).get("kind") == "human"
    contenido = (linea.get("message") or {}).get("content")
    return isinstance(contenido, str) or not any(b.get("type") == "tool_result" for b in contenido or [])


def ya_guardado(lineas):
    """True si desde el último mensaje de la persona se ha llamado a una herramienta de guardar."""
    guardado = False
    for linea in lineas:
        if es_mensaje_de_persona(linea):
            guardado = False
        elif linea.get("type") == "assistant":
            contenido = (linea.get("message") or {}).get("content")
            if isinstance(contenido, list):
                guardado = guardado or any(
                    b.get("type") == "tool_use" and b.get("name") in GUARDAR for b in contenido)
    return guardado


def main():
    datos = json.loads(sys.stdin.buffer.read().decode("utf-8") or "{}")
    if datos.get("stop_hook_active"):  # ya se ha pedido la revisión en este turno
        return
    with open(datos["transcript_path"], encoding="utf-8") as f:
        lineas = [json.loads(x) for x in f if x.strip()]
    if not ya_guardado(lineas):
        print(json.dumps({"decision": "block", "reason": MOTIVO}, ensure_ascii=False))


if __name__ == "__main__":
    try:
        sys.stdout.reconfigure(encoding="utf-8")
        main()
    except Exception:
        pass
    sys.exit(0)
