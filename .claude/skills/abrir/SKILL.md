---
name: abrir
description: Abre la sesión de trabajo en el vault. Trae lo último de git, enseña los handoffs abiertos y dice por dónde seguir. Úsala con «/abrir», «abrir sesión» o «empezamos».
---

# Abrir sesión

Un handoff es la nota que deja un chat en Engram para que otro siga el trabajo.

1. **Traer lo último** de la rama actual con `git pull --ff-only`. Si falla, se para y se avisa; no se resuelve a ciegas.
2. **Handoffs abiertos.** `mem_search` «Handoff» en el proyecto `demoobsidian`, y quedarse con los que empiezan por `Estado: abierto`.
   - Se enseñan uno por línea, con su nombre y su fecha. Si no hay ninguno, se dice en una línea.
   - Si la persona nombra uno, se abre con `mem_get_observation` y se cuenta qué quedó a medias. Después se le añade al final, con `mem_update`, la línea `Retomado el <AAAA-MM-DD> en el chat: <tema>`, sin tocar el resto. Así `/cerrar` sabe cuál le toca cerrar.
   - Si alguno lleva más de 7 días sin tocarse, se pregunta si se cierra o se sigue. Lo decide la persona.
3. **Qué ha llegado** con el pull, en lenguaje normal: qué proyectos han cambiado y en qué. Si no hay nada, se dice en una línea.
4. **Por dónde seguir**, en una frase. Si no está claro, se dice.

Las herramientas se cargan con `ToolSearch`: `select:mcp__engram__mem_search,mcp__engram__mem_get_observation,mcp__engram__mem_update`.

Aparte del pull y de la marca en el handoff, abrir no cambia nada. El informe cabe en una pantalla.
