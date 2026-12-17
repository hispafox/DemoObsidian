---
name: cerrar
description: Cierra la sesión de trabajo en el vault. Guarda lo decidido en Engram, deja un handoff si queda algo pendiente, escribe el histórico del chat en local y sube los cambios pendientes de este chat. Úsala con «/cerrar», «cierra sesión» o «lo dejo por hoy».
---

# Cerrar sesión

El repositorio es público. Las memorias (`.engram/`) y los históricos (`_chats/`) están en `.gitignore` y no se suben nunca, tampoco con `git add -f`.

1. **Revisar qué queda sin subir:** `git status --short` y los commits locales sin empujar.
2. **Guardar en Engram** las decisiones y las consultas de la sesión que falten, según la skill `memoria`. Si no hubo ninguna, no se inventa.
3. **Cerrar los handoffs retomados.** `mem_search` «Handoff», y quedarse con los abiertos que este chat ha retomado. Lo que siga pendiente pasa al handoff nuevo del paso 4. Después, con `mem_update`, la primera línea del viejo pasa a `Estado: cerrado el <AAAA-MM-DD>`, y el resto se deja como estaba. Si no está claro que sea de este chat, se pregunta antes de cerrarlo.
4. **Handoff nuevo, solo si queda algo para otro chat.** Con `mem_save`: título `Handoff: <tema del chat>`, `topic_key` `handoff/<AAAA-MM-DD>-<tema>`, tipo `decision`. Si este chat ya creó uno, se usa su misma clave. La primera línea es `Estado: abierto`. Después: objetivo, hecho, decisiones con su número, qué queda a medias y un texto listo para pegar en el chat siguiente.
5. **Commit y push** de la rama actual, solo con los archivos que ha tocado este chat y nunca con `git add -A`. Antes se mira el diff, porque lo que se sube lo puede leer cualquiera. Si hay cambios de otro chat, se dejan fuera y se dice cuáles son. Si no hay cambios, no hay commit.
6. **Histórico**, siempre, en `_chats/AAAA-MM-DD — <tema del chat>.md`. Se queda en esta máquina. Lleva las propiedades `tipo: historico-chat`, `fecha`, `chat` y `handoff` (el número de la memoria, vacío si no hay). Dentro, por este orden:
   - cómo fue, por orden;
   - qué se decidió, con el número de cada memoria;
   - qué se aprendió;
   - qué quedó en marcha;
   - los commits, con su hash y una frase;
   - los errores propios.

   Un chat corto tiene un histórico corto; no se rellena.
7. **Informar** en dos líneas: qué se subió y qué queda abierto. Si hay handoff abierto, se da el texto para pegar.

Las herramientas se cargan con `ToolSearch`: `select:mcp__engram__mem_save,mcp__engram__mem_search,mcp__engram__mem_get_observation,mcp__engram__mem_update`.
