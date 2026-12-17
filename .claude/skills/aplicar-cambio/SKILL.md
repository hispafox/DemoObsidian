---
name: aplicar-cambio
description: Aplica a los documentos del vault una propuesta de cambio que una persona aprueba con su nombre, o anota su rechazo. Enseña antes la lista de lo que cambia y espera el visto bueno. Úsala con «aplica el cambio», «apruebo la propuesta», «aprobada por…», «la rechazo» o «rechazada por…».
---

# Aplicar un cambio

Es la única skill que cambia los documentos de los proyectos. Necesita dos cosas de una persona: su nombre y el visto bueno a la lista.

## 1. Quién decide

- Tiene que constar el nombre de quien aprueba o rechaza. Si no lo ha dicho, se pregunta. No se saca de git, del correo ni de `propone`, y Claude no puede ser quien decide.
- Si hay varias propuestas posibles, se pregunta cuál.
- Si está en `propuesta`, se avisa de que no se ha revisado y se pregunta si se revisa antes o se sigue así. Si la revisión recomienda «falta un dato» o «descartar», se recuerda antes de seguir.
- Si está `aplicada` o `rechazada`, se dice y no se hace nada más.

Si la rechaza, se pasa a «Si se rechaza».

## 2. Preparar la lista

Todavía no se escribe nada.

1. Abrir cada documento y comprobar que el valor de ahora es el que dice la propuesta. Si ya no lo es, se para y se cuenta.
2. Buscar el valor antiguo en los demás documentos del proyecto, ficha incluida: por el valor, por otras formas de escribirlo y por la referencia de la pieza o del requisito. Mirar también los totales y los cálculos que salen de él.
3. Separar lo encontrado:
   - **Queda mal** con el cambio: entra en la lista, aunque la propuesta no lo nombre.
   - **Está bien como está:** el mismo número para otra cosa, una medida ya tomada o una fila del Historial. No se toca.
   - **No se puede arreglar aquí:** una imagen, o un cálculo que tiene que rehacer una persona. Se avisa aparte.

`material` y las demás propuestas no se cambian nunca.

## 3. Enseñar la lista y esperar

| N.º | Documento y sección | Antes | Después | En la propuesta |
| --- | --- | --- | --- | --- |
| 1 | [[documento#sección]] | valor de ahora | valor nuevo | Sí |
| 2 | [[otro documento#sección]] | valor de ahora | valor nuevo | No, encontrado al buscar |

Debajo de la tabla van la versión a la que sube cada documento y lo que no se puede arreglar aquí.

Se pide el visto bueno y se termina el turno. Haber aprobado la propuesta no vale como visto bueno a la lista, porque la lista puede traer sitios que la propuesta no tenía. Si la persona quita o corrige algo, se enseña la lista otra vez.

## 4. Aplicar

Con el visto bueno, y en este orden:

1. **La propuesta:** `estado: aprobada`, `decide` con el nombre y `fecha_decision` de hoy.
2. **Los documentos:** solo lo que está en la lista. No se arregla nada más, ni erratas ni formato.
3. **La versión** de cada documento cambiado: `version` sube uno, una sola vez aunque tenga varios cambios.
4. **El Historial** de cada uno: una fila nueva al final con la versión, la fecha, qué cambia y el enlace `[[propuesta]]`. Las filas anteriores no se tocan. La ficha del proyecto no tiene versión ni Historial, y no se le añaden.
5. **Comprobar** con `git diff` que solo ha cambiado lo de la lista, más la versión y el Historial.
6. **Cerrar la propuesta:** `estado: aplicada` y, en «Decisión», quién la aprobó, la fecha, los documentos que han cambiado con su versión y, si los hay, los sitios añadidos al buscar y lo que queda por arreglar.

Si algo falla a medias, la propuesta se queda en `aprobada` y se dice qué se ha cambiado y qué no.

## Si se rechaza

Hace falta el motivo; si no lo ha dado, se pregunta. En la propuesta se pone `estado: rechazada`, `decide` y `fecha_decision`, y en «Decisión» quién la rechazó, la fecha y el motivo con sus palabras. Los documentos no se tocan y la propuesta no se borra.

## Al acabar

Se dice qué documentos han cambiado y a qué versión, con el enlace a la propuesta, y qué queda por arreglar. No se hace commit si no lo piden.
