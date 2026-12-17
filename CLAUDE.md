# Vault de Obsidian del equipo de ingeniería

## Dónde está cada cosa

- Los documentos que valen están en `proyectos`, en Markdown. Hay una carpeta por proyecto, con su código y su nombre. La ficha del proyecto se llama igual que la carpeta, y los demás documentos llevan el código delante.
- Dentro de cada proyecto, las imágenes van en `img` y las propuestas de cambio en `cambios`. Esas carpetas se crean cuando hagan falta.
- Las tareas de cada proyecto están en su documento `<código> Tareas`, con la plantilla `Tareas`.
- Los originales están en `material`. Se leen y no se modifican nunca.
- Los documentos se enlazan con `[[nombre]]`.

## Consultas

- Cada dato se contesta con su documento y su sección.
- Si dos documentos no coinciden, se dan los dos valores y de dónde sale cada uno.
- Si el dato no está, se dice que no está. No se rellena con lo que suele ser normal.
- Una consulta no cambia ningún documento. Al contestarla se guarda en Engram, con la skill `memoria`. La skill `novedades` no guarda nada.

## Cambios

- Un cambio se escribe aparte, en `cambios`. El documento solo se toca cuando una persona lo aprueba con su nombre. Las tareas son la excepción: se apuntan y se cierran directamente, con la skill `tareas`.

## Memoria

- Las decisiones sobre cómo se trabaja aquí se guardan en Engram, proyecto `demoobsidian`, con la skill `memoria`. No se duplican en la memoria de Claude Code.
- Los datos de los proyectos no se copian en Engram: de una consulta se guarda la pregunta y en qué documento y sección está la respuesta.
- El repositorio es público. Las memorias (`.engram/`) y los históricos de chats (`_chats/`) se quedan en local.
