# Scripts de Python para Engram

Engram guarda la memoria de Claude Code en una base SQLite local, `~/.engram/engram.db`. Estos scripts se apoyan en ella. Solo usan la biblioteca estándar de Python y no llevan ninguna memoria dentro: cada uno lee la base de la máquina donde se ejecuta.

| Script | Qué hace | Cuándo se ejecuta |
|---|---|---|
| `buscar_memoria.py` | Pone delante de Claude los títulos de las memorias que tienen que ver con el mensaje | Solo, en cada mensaje (hook `UserPromptSubmit`) |
| `revisar_guardado.py` | Si en el turno no se ha guardado nada, pide a Claude que lo revise | Solo, al acabar cada respuesta (hook `Stop`) |
| `panel.py` | Genera una página HTML para ver y buscar las memorias del proyecto | A mano |
| `importar_memorias.py` | Pasa a Engram las memorias en Markdown de Claude Code | A mano, una vez |
| `inventario_engram.py` | Enseña qué proyectos y repositorios usan Engram en la máquina | A mano |
| `pre-commit` | Mete en cada commit una copia de las memorias del proyecto (es de shell, no de Python) | Solo, en cada commit |

`panel.py` necesita a su lado `panel_plantilla.html` y `buscar_memoria.py`.

## Instalarlos en un repositorio

1. Copia los scripts en `.claude/engram/`.
2. Añade `.engram/` a `.gitignore`.
3. Activa los dos hooks en `.claude/settings.local.json`, con la ruta de tu Python y la de tu repositorio:

```json
{
  "hooks": {
    "UserPromptSubmit": [
      { "hooks": [{ "type": "command", "command": "\"C:/ruta/python.exe\" \"C:/ruta/repositorio/.claude/engram/buscar_memoria.py\"", "timeout": 15 }] }
    ],
    "Stop": [
      { "hooks": [{ "type": "command", "command": "\"C:/ruta/python.exe\" \"C:/ruta/repositorio/.claude/engram/revisar_guardado.py\"", "timeout": 15 }] }
    ]
  }
}
```

El `pre-commit` es opcional y va en `.git/hooks/`. Con él, `.engram/` no puede estar en `.gitignore`, porque su trabajo es subir las memorias. No lo uses en un repositorio público.

## Usarlos a mano

```
python panel.py
python importar_memorias.py <carpeta_de_memorias> <proyecto>
python inventario_engram.py <carpeta_de_repositorios>
```

## Datos que enseñan o guardan

- `inventario_engram.py` escribe en pantalla los nombres de todos los proyectos de la máquina.
- `panel.py` mete las memorias dentro del HTML que genera.
- `buscar_memoria.py` apunta el principio de cada mensaje en `~/.engram/logs/hook-busqueda.jsonl`.

## Tests

Cada script tiene el suyo, con datos inventados:

```
python -m unittest discover -p "test_*.py"
```
