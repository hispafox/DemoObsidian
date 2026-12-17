---
name: cerrar
description: Cierra la sesión de trabajo en el vault. Guarda lo decidido y el handoff en Engram, escribe el histórico del chat en local y sube los cambios pendientes de este chat. Úsala con «/cerrar», «cierra sesión» o «lo dejo por hoy».
---

# Cerrar sesión

El repositorio es público. Las memorias (`.engram/`) y los históricos (`_chats/`) están en `.gitignore` y no se suben nunca, tampoco con `git add -f`.

1. **Revisar qué queda sin subir:** `git status --short` y los commits locales sin empujar.
2. **Guardar en Engram** las decisiones de la sesión que falten, según la skill `memoria`. Si no hubo ninguna, no se inventa.
3. **Handoff** con `mem_save`: título `Handoff: <tema del chat>`, `topic_key` `handoff/<AAAA-MM-DD>-<tema>`, tipo `decision`. Si el chat ya tiene uno, se usa su misma clave. La primera línea es `Estado: abierto`, o `Estado: cerrado` si el tema está terminado. Después: objetivo, hecho, decisiones con su número, qué queda a medias y un texto listo para pegar en el chat siguiente.
4. **Histórico** en `_chats/AAAA-MM-DD — <tema del chat>.md`: cómo fue por orden, qué se decidió, qué se aprendió, qué quedó en marcha y los errores propios. Se queda en esta máquina.
5. **Commit y push** de la rama actual, solo con los archivos que ha tocado este chat y nunca con `git add -A`. Antes se mira el diff, porque lo que se sube lo puede leer cualquiera. Si no hay cambios, no hay commit.
6. **Informar** en dos líneas: qué se subió y qué queda abierto. Si el handoff queda abierto, se da el texto para pegar.

Las herramientas se cargan con `ToolSearch`: `select:mcp__engram__mem_save,mcp__engram__mem_search`.
