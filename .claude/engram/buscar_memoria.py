"""Hook UserPromptSubmit: pone delante las memorias de Engram que tienen que ver con el mensaje.

Lo ejecuta Claude Code en cada mensaje, así que no depende de que Claude se acuerde.
El proyecto sale de la carpeta raíz del repositorio git, en minúsculas, y sirve igual en cualquier
repositorio.
Busca solo en las memorias de ese proyecto; las personales de otros proyectos no salen aquí.
Nunca bloquea el mensaje: ante cualquier error sale en silencio con código 0.

Cómo decide qué traer:
- Cada palabra del mensaje puntúa según lo rara que es en los títulos de las memorias del
  proyecto: la que sale en uno o dos títulos («Mouser») cuenta mucho; la que sale en muchos
  («proyecto»), casi nada. Se calcula en cada mensaje, así que se adapta cuando crecen.
- Las siglas y los nombres propios (BOM, Mouser, Obsidian) pesan el doble: son los que
  identifican herramientas, proveedores y proyectos. Una palabra corriente suelta no basta.
- Las palabras corrientes del español («verdad», «local», «tiempo») no cuentan nunca, aunque
  sean raras en los títulos.
- Solo pasa la memoria que llega al umbral, como mucho tres, y solo el título.
- Las memorias fijadas con mem_pin (reglas que tienen que salir siempre) tienen un umbral más
  bajo: les basta una palabra algo rara del mensaje.
- Cada ejecución queda apuntada en ~/.engram/logs/hook-busqueda.jsonl, fuera del vault.
"""
import datetime
import json
import math
import os
import re
import sqlite3
import subprocess
import sys

BASE = os.path.join(os.path.expanduser("~"), ".engram")
DB = os.path.join(BASE, "engram.db")
REGISTRO = os.path.join(BASE, "logs", "hook-busqueda.jsonl")
MAXIMO = 3
# Un nombre propio que sale en un solo título vale 2; una palabra corriente igual de rara, 1.
# Con 1,5 pasa el nombre propio solo, o dos palabras corrientes raras juntas, pero no una suelta.
UMBRAL = 1.5
# Las memorias fijadas (mem_pin) son reglas que tienen que salir aunque se nombren con una
# sola palabra corriente («archiva», «handoff»): les basta con una palabra algo rara.
UMBRAL_FIJADA = 0.5

VACIAS = set("""
a al algo algun alguna algunas alguno algunos ante antes asi aun aunque bien cada como con contra cual
cuando de del desde donde dos el ella ellas ello ellos en entonces entre era eres es esa esas ese eso esos
esta estas este esto estos estoy ha hace hacer hay he hemos la las le les lo los mas me mi mis mucho muy
nada ni no nos nosotros o os otra otras otro otros para pero poco por porque que quien se sea ser si sin
sobre solo son su sus tambien te tengo tenemos ti tiene tienen todo todos tu tus un una unas uno unos usted
vale vamos va voy ya yo quiero quieres puedes puedo mira oye bueno pues vez veces ahora hoy luego dime
tal verdad local tiempo cosa cosas tema temas momento parte forma manera caso ejemplo favor acuerdo claro
cierto seguro igual mismo misma mejor peor bastante demasiado siempre nunca tarde pronto aqui alli ahi
dentro fuera arriba abajo encima despues durante mientras hasta segun tras vale ok gracias hola adios
decir dices dice digo dicho hecho haces hago hacemos poder puede pueden podemos podria podrias querer
quiere queremos saber sabes sabe se ver veo ves vemos mirar miro miras dar doy das poner pongo pones
creo crees cree parece parecer pasar pasa pasado paso seguir sigue llevar lleva dejar deja dejamos tener
estar esta estamos estan ir vas van venir viene haber habia hubo sido sera seria estaria tienes
consultalo consulta consultar revisa revisar revisalo mira miralo dime dimelo digame explica explicame
entiendes entendido entiendo vale perfecto adelante espera esperate momento please por
nuevo nueva nuevos nuevas otra vez varias varios muchos muchas pocos pocas todo toda todas
pedro claude chat sesion mensaje
http https www com org net html
""".split())

TILDES = str.maketrans("áéíóúüñ", "aeiouun")


def normalizar(texto):
    return (texto or "").lower().translate(TILDES)


def palabras(texto):
    """Palabras con contenido: sin tildes, de tres letras o más y fuera de la lista de vacías."""
    vistas = []
    for p in re.findall(r"[a-z0-9]{3,}", normalizar(texto)):
        if p not in VACIAS and p not in vistas:
            vistas.append(p)
    return vistas


def coincide(palabra, token):
    """Iguales, o una es el principio de la otra si la corta tiene cinco letras o más
    (así «oportunidades» casa con «oportunidad» y «factura» con «facturacion»)."""
    if palabra == token:
        return True
    corta, larga = sorted((palabra, token), key=len)
    return len(corta) >= 5 and larga.startswith(corta)


def nombres_propios(memorias):
    """Palabras que en algún título van en mayúscula sin ser la primera: siglas y nombres propios
    (BOM, Mouser, Obsidian). Son las que identifican herramientas, proveedores y proyectos."""
    propios = set()
    for m in memorias:
        for i, w in enumerate(re.findall(r"[A-Za-zÁÉÍÓÚÜÑáéíóúüñ0-9]{3,}", m.get("title", ""))):
            if (w.isupper() and not w.isdigit()) or (i > 0 and w[0].isupper()):
                propios.add(normalizar(w))
    return propios


def puntuar(mensaje, memorias):
    """Devuelve [(puntos, memoria)] de las que llegan al umbral, de más a menos puntos.

    memorias: lista de dicts con id, type, title y topic_key.
    Una palabra pesa según lo rara que es en los títulos, y el doble si es sigla o nombre propio.
    El umbral está puesto para que un nombre propio raro baste solo y una palabra corriente, no.
    """
    claves = palabras(mensaje)
    if not claves or not memorias:
        return []
    tokens = [set(palabras(f"{m.get('title', '')} {m.get('topic_key', '')}".replace("-", " "))) for m in memorias]
    propios = nombres_propios(memorias)
    n = len(memorias)
    # Rareza entre 0 y 1: 1 si la palabra sale en un solo título, menos cuantos más títulos la
    # tengan. Así el umbral no depende de cuántas memorias haya.
    maxima = math.log((n + 1) / 1.5) or 1.0
    peso = {}
    for c in claves:
        df = sum(1 for t in tokens if any(coincide(c, x) for x in t))
        if df:
            rareza = max(math.log((n + 1) / (df + 0.5)), 0.0) / maxima
            peso[c] = rareza * (2.0 if any(coincide(c, p) for p in propios) else 1.0)
    resultado = []
    for m, t in zip(memorias, tokens):
        puntos = sum(w for c, w in peso.items() if any(coincide(c, x) for x in t))
        if puntos >= (UMBRAL_FIJADA if m.get("pinned") else UMBRAL):
            resultado.append((round(puntos, 2), m))
    resultado.sort(key=lambda r: (-r[0], -int(r[1].get("id", 0))))
    return resultado[:MAXIMO]


def proyecto(cwd):
    try:
        raiz = subprocess.run(["git", "rev-parse", "--show-toplevel"], cwd=cwd, capture_output=True,
                              text=True, timeout=3).stdout.strip()
    except Exception:
        raiz = ""
    # En minúsculas porque así guarda Engram el proyecto: «DemoObsidian» es «demoobsidian».
    return os.path.basename(raiz or cwd.rstrip("\\/")).lower()


def cargar_memorias(proy, db=DB):
    """Solo las memorias del proyecto."""
    con = sqlite3.connect(f"file:{db}?mode=ro", uri=True)
    try:
        filas = con.execute(
            "SELECT id, type, title, topic_key, scope, pinned FROM observations "
            "WHERE project = ? AND deleted_at IS NULL",
            (proy,)).fetchall()
    finally:
        con.close()
    return [{"id": i, "type": t, "title": ti or "", "topic_key": k or "", "scope": s or "project",
             "pinned": bool(f)} for i, t, ti, k, s, f in filas]


def apuntar(proy, mensaje, elegidas):
    try:
        os.makedirs(os.path.dirname(REGISTRO), exist_ok=True)
        with open(REGISTRO, "a", encoding="utf-8") as f:
            f.write(json.dumps({
                "cuando": datetime.datetime.now().isoformat(timespec="seconds"),
                "proyecto": proy,
                "mensaje": mensaje[:300],
                "claves": palabras(mensaje),
                "traidas": [{"id": m["id"], "puntos": p} for p, m in elegidas],
            }, ensure_ascii=False) + "\n")
    except Exception:
        pass


def main():
    datos = json.loads(sys.stdin.buffer.read().decode("utf-8") or "{}")
    mensaje, cwd = datos.get("prompt", ""), datos.get("cwd") or os.getcwd()
    proy = proyecto(cwd)
    elegidas = puntuar(mensaje, cargar_memorias(proy))
    apuntar(proy, mensaje, elegidas)
    if not elegidas:
        return
    lineas = "\n".join(f"- #{m['id']} ({m['type']}{', personal' if m.get('scope') == 'personal' else ''}) "
                       f"{m['title']}" for _, m in elegidas)
    contexto = (f"MEMORIA DE ENGRAM (proyecto {proy}), títulos que coinciden con este mensaje:\n{lineas}\n\n"
                "Si alguna viene al caso, ábrela con mem_search antes de actuar y di de qué memoria sale "
                "lo que vas a hacer. Si ninguna viene al caso, ignóralas.")
    print(json.dumps({"hookSpecificOutput": {"hookEventName": "UserPromptSubmit",
                                             "additionalContext": contexto}}, ensure_ascii=False))


if __name__ == "__main__":
    try:
        sys.stdout.reconfigure(encoding="utf-8")
        main()
    except Exception:
        pass
    sys.exit(0)
