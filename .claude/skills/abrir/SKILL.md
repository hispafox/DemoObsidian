---
name: abrir
description: Abre la sesión de trabajo en el vault. Trae lo último de git, enseña los handoffs abiertos y dice por dónde seguir. Úsala con «/abrir», «abrir sesión» o «empezamos».
---

# Abrir sesión

1. **Traer lo último** de la rama actual con `git pull --ff-only`. Si falla, se para y se avisa; no se resuelve a ciegas.
2. **Handoffs abiertos.** `mem_search` «Handoff» en el proyecto `demoobsidian`, y quedarse con los que empiezan por `Estado: abierto`. Uno por línea, con su nombre y su fecha. Si la persona nombra uno, se abre con `mem_get_observation` y se cuenta qué quedó a medias.
3. **Qué ha llegado** con el pull, en lenguaje normal. Si no hay nada, se dice en una línea.
4. **Por dónde seguir**, en una frase. Si no está claro, se dice.

Las herramientas se cargan con `ToolSearch`: `select:mcp__engram__mem_search,mcp__engram__mem_get_observation`.

Aparte del pull, abrir no cambia nada. El informe cabe en una pantalla.
