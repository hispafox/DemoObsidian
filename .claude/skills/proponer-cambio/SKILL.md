---
name: proponer-cambio
description: Escribe una propuesta de cambio sobre los documentos de un proyecto del vault, con su plantilla y en su carpeta cambios, sin tocar ningún documento. Úsala cuando alguien quiera cambiar, corregir, añadir o quitar algo de un proyecto («cambia el relé a 10 A», «hay que corregir el precio», «propón…»), aunque no diga la palabra propuesta.
---

# Proponer un cambio

Escribe un solo fichero: la propuesta. Los documentos del proyecto no se tocan, aunque el cambio sea pequeño o parezca evidente.

## Pasos

1. **Leer antes de preguntar.** Averiguar el proyecto y abrir los documentos que tienen el dato. Si encajan varios proyectos, se pregunta cuál es. Mirar también en `cambios` si ya hay una propuesta sobre lo mismo; si la hay, se dice y se pregunta si se sigue con ella.
2. **Preguntar lo que falte**, todo en un mensaje, y esperar la respuesta. Hace falta saber:
   - qué cambia, con el valor nuevo y su unidad;
   - por qué;
   - quién lo propone, con su nombre.

   Lo que ya esté en la conversación o en los documentos no se pregunta. El nombre no se saca de git ni del correo. Si la persona no sabe algo, no se rellena: se anota en «Lo que no hemos mirado».
3. **Buscar a qué afecta.** El valor actual en todos los documentos del proyecto, y lo que dice la ficha en «Quién depende de quién».
4. **Escribir la propuesta** a partir de `plantillas/Propuesta de cambio.md`, en `proyectos/<proyecto>/cambios/<código> <el cambio en una frase>.md`. La carpeta se crea si no existe. No se escribe encima de otra propuesta.

## Qué lleva

- **Propiedades:** `proyecto` con el enlace a la ficha entre comillas, `propone`, `fecha` de hoy y `estado: propuesta`. `decide` y `fecha_decision` se quedan vacías.
- **Qué proponemos:** por cada sitio, el enlace `[[documento#sección]]`, el texto o el valor de ahora copiado tal cual, y cómo queda.
- **Por qué:** el motivo que ha dado la persona. Si hay otra forma de resolverlo, se nombra.
- **Lo que ya hemos mirado:** lo comprobado, con su documento y su sección.
- **Lo que no hemos mirado:** lo que falta por comprobar. Si no queda nada, se dice.
- **Revisión** y **Decisión:** vacías. Las rellenan `revisar-propuestas` y `aplicar-cambio`.

El comentario de ayuda de la plantilla, entre `%%`, no se copia.

## Al acabar

Se enlaza la propuesta, se dice en una frase qué cambiaría y qué queda sin mirar. El paso siguiente es `revisar-propuestas`.
