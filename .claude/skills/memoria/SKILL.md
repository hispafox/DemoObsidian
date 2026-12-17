---
name: memoria
description: Busca y guarda en Engram las decisiones sobre cómo se trabaja en este vault y las consultas que se contestan. Úsala cuando alguien diga «recuerda», «apunta que», «¿qué acordamos…?» o «¿te acuerdas…?», cuando se acuerde una forma de trabajar y al contestar una consulta. Los datos de los proyectos no van aquí; se consultan con la skill consultar.
---

# Memoria en Engram

El proyecto de Engram es `demoobsidian`. Las memorias están solo en esta máquina: no se suben al repositorio, que es público.

## Qué va en Engram y qué no

- **Sí:** decisiones sobre cómo se trabaja, preferencias, el handoff de cada chat y las consultas sobre los proyectos.
- **No:** datos de los proyectos (valores, precios, fechas, proveedores). Esos están en los documentos de `proyectos`, y un cambio se propone en `cambios`. Si una memoria y un documento no coinciden en un dato, vale el documento.
- **De una consulta** se guarda qué se preguntó, en qué documento y sección está la respuesta, o dónde se buscó si no está, y la fecha. El valor no se copia: se vuelve a leer en el documento.

## Buscar

Un hook muestra en cada mensaje los títulos que coinciden. Busca por palabras, así que antes de actuar sobre algo acordado se busca también con `mem_search`, probando sinónimos. Solo en este proyecto.

Al usar una memoria se dice cuál es, con su número. Si dos se contradicen, se pregunta cuál vale.

## Guardar

Con `mem_save`, en cuanto se toma la decisión o se contesta la consulta. Un hook lo revisa al acabar cada respuesta y, si no se ha guardado nada, pide comprobarlo.

- **Título:** la regla, o lo que se preguntó, en una frase que se entienda sin abrirla.
- **Contenido:** qué se decidió, por qué, quién, la fecha y cómo se aplica.
- **`type`:** `decision`, `policy` o `preference`; para una consulta, `discovery`.
- **`topic_key`:** estable, para actualizar la memoria en vez de duplicarla. En una consulta empieza por `consulta/`.
- **`scope`:** `project`.

Las herramientas se cargan con `ToolSearch`: `select:mcp__engram__mem_search,mcp__engram__mem_save,mcp__engram__mem_get_observation`.

No se ejecuta `engram sync`: exporta las memorias a la carpeta del repositorio.
