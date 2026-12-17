---
name: tareas
description: Enseña, apunta y cierra las tareas de un proyecto del vault, en su documento «<código> Tareas». Al cerrar una, mira si otra la estaba esperando. Úsala con «¿qué tareas hay?», «¿qué tengo pendiente?», «apunta una tarea», «me pongo con la 3», «la 3 ya está» o «cierra la tarea».
---

# Tareas de un proyecto

Cada proyecto tiene las suyas en `proyectos/<proyecto>/<código> Tareas.md`. Esta skill solo escribe en ese documento. Apuntar o cerrar una tarea no necesita propuesta, pero si la tarea obliga a cambiar un dato de otro documento, eso va con `proponer-cambio`.

Lo primero es saber de qué proyecto se trata. Si no está claro, se pregunta. Para enseñar las tareas de una persona sin decir proyecto, se miran todos.

## La tabla

- **N.º:** correlativo dentro del proyecto. No se reutiliza ni se cambia, y las filas no se borran.
- **Qué hay que hacer:** una acción que se entienda sin abrir nada más. Si tiene plazo, va aquí.
- **Quién:** una persona, con su departamento si se sabe, o un departamento. Si no se sabe, se deja vacío; no se supone.
- **De dónde sale:** el enlace a un documento o a una propuesta, `[[documento#sección]]`. Sin alias, porque la barra `|` rompe la tabla.
- **Estado:** `Pendiente`, `En curso`, `Hecha` o `Espera a <n.º>`. Si espera a varias, `Espera a 2 y 5`.
- **Hecha el:** la fecha, `AAAA-MM-DD`, solo en las hechas.

## Enseñar

Las que no están hechas, con su número, quién y estado: primero En curso, luego Pendiente y al final las que esperan, diciendo a qué esperan. Las hechas, solo si las piden. Si el documento no existe o no tiene tareas abiertas, se dice. Enseñar no escribe nada.

## Apuntar

1. Hace falta qué hay que hacer y de dónde sale. Lo que falte se pregunta en un solo mensaje, junto con quién la hace. Si no se sabe quién, se apunta igual.
2. Mirar si ya hay una tarea abierta para lo mismo. Si la hay, se dice y no se duplica.
3. Si el documento no existe, se crea con `plantillas/Tareas.md`, con `proyecto` enlazado a la ficha entre comillas y sin el comentario entre `%%`.
4. Añadir la fila al final, con el número siguiente al más alto. Estado `Pendiente`, o `Espera a <n.º>` si depende de otra que existe y no está hecha.

Si alguien empieza una tarea o cambia quién la hace, se cambia solo esa celda. Si la tarea espera a otra, se avisa antes de ponerla `En curso`.

## Cerrar

1. Localizar la tarea por su número o por lo que dice. Si encajan varias, se pregunta cuál. Si ya está hecha, se dice. Si espera a otra sin hacer, se avisa y se pregunta antes de cerrarla.
2. Solo se cierra cuando una persona dice que está hecha. Se pone `Hecha` y, en «Hecha el», la fecha que diga o la de hoy.
3. **Mirar si otra la esperaba:** buscar su número en todos los `Espera a` de la tabla, como número entero (la 1 no es la 12).
   - Si era lo único que esperaba, pasa a `Pendiente`.
   - Si espera también a otras, se quita solo este número.

## Al acabar

Se enlaza el documento y se dice qué tareas se han apuntado o cerrado, con su número. Al cerrar, se dice también cuáles han quedado libres y de quién son, o que ninguna la esperaba. No se hace commit si no lo piden.
