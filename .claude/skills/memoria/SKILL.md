---
name: memoria
description: Busca y guarda en Engram las decisiones sobre cómo se trabaja en este vault. Úsala cuando alguien diga «recuerda», «apunta que», «¿qué acordamos…?» o «¿te acuerdas…?», y cuando se acuerde una forma de trabajar. Los datos de los proyectos no van aquí; se consultan con la skill consultar.
---

# Memoria en Engram

El proyecto de Engram es `demoobsidian`. Las memorias están solo en esta máquina: no se suben al repositorio, que es público.

## Qué va en Engram y qué no

- **Sí:** decisiones sobre cómo se trabaja, preferencias y el handoff de cada chat.
- **No:** datos de los proyectos (valores, precios, fechas, proveedores). Esos están en los documentos de `proyectos`, y un cambio se propone en `cambios`. Si una memoria y un documento no coinciden en un dato, vale el documento.
- Una consulta no guarda nada.

## Buscar

Un hook muestra en cada mensaje los títulos que coinciden. Busca por palabras, así que antes de actuar sobre algo acordado se busca también con `mem_search`, probando sinónimos. Solo en este proyecto.

Al usar una memoria se dice cuál es, con su número. Si dos se contradicen, se pregunta cuál vale.

## Guardar

Con `mem_save`, en cuanto se toma la decisión:

- **Título:** la regla en una frase que se entienda sin abrirla.
- **Contenido:** qué se decidió, por qué, quién, la fecha y cómo se aplica.
- **`type`:** `decision`, `policy` o `preference`.
- **`topic_key`:** estable, para actualizar la memoria en vez de duplicarla.
- **`scope`:** `project`.

Las herramientas se cargan con `ToolSearch`: `select:mcp__engram__mem_search,mcp__engram__mem_save,mcp__engram__mem_get_observation`.

No se ejecuta `engram sync`: exporta las memorias a la carpeta del repositorio.
