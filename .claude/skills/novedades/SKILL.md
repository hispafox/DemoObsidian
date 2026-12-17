---
name: novedades
description: Cuenta qué ha cambiado en un proyecto del vault. Primero lo que ya vale, después lo propuesto y al final las tareas de quien pregunta; si dice su departamento, lo cuenta desde ahí. No escribe nada. Úsala con «¿qué hay de nuevo en…?», «¿qué ha cambiado?», «ponme al día» o «novedades de P-101 para Compras».
allowed-tools: Read, Grep, Glob
---

# Novedades de un proyecto

Solo lee. No escribe en el vault ni guarda la consulta en Engram, aunque las demás consultas sí se guarden. Si encuentra un error, lo cuenta.

## Antes de contar

- **Proyecto:** si no está claro cuál es, se pregunta.
- **Desde cuándo:** lo que diga la persona. Si no lo dice, los últimos 30 días, y se indica en la respuesta.
- **Quién pregunta:** el nombre que haya dicho o el que ya conste en la conversación o en la memoria. No se saca de git ni del correo. Si no se sabe, se cuentan las novedades y se pregunta al final, para enseñarle sus tareas.
- **Departamento:** solo si lo dice. No se supone por el nombre.

## De dónde sale

1. **Lo que ya vale:** las filas del «Historial» de cada documento dentro del plazo, y las propuestas `aplicada` de `cambios` por su `fecha_decision`. La ficha no tiene Historial, así que sus cambios solo están en las propuestas. Un cambio que sale en los dos sitios se cuenta una vez. El valor se comprueba en el documento, porque puede diferir de lo propuesto; lo explica «Decisión». La versión 1 de un documento es que se ha incorporado, no un cambio: todas juntas, en una línea.
2. **Lo propuesto:** las propuestas en `propuesta`, `revisada` o `aprobada`, sean de cuando sean, con su estado y la recomendación si está revisada. Las `rechazada` dentro del plazo, en una línea con el motivo.
3. **Sus tareas:** en `<código> Tareas`, las que no están hechas y llevan su nombre en «Quién». Si ha dicho su departamento, también las del departamento, separadas de las suyas.

El «Registro de cambios» viene del original y no son cambios de este vault: no se cuenta como novedad.

## Desde su departamento

Si lo dice, en los puntos 1 y 2 va primero lo que le toca y qué supone para su trabajo: a Compras, por ejemplo, las piezas, los precios y los proveedores; a Calidad, los requisitos y los ensayos. Lo demás se resume en una línea por cambio, sin callarlo. Lo que supone sale de los documentos o de la propuesta; si no consta, no se deduce.

## Respuesta

Tres apartados, siempre en este orden:

1. **Ya vale:** qué ha cambiado, de qué valor a cuál, desde cuándo, quién lo decidió y el enlace `[[documento#sección]]`. Si se aplicó con algo por comprobar, se dice.
2. **Propuesto, todavía no vale:** qué cambiaría, en qué estado está y el enlace a la propuesta. Se deja claro que el dato bueno sigue siendo el del documento.
3. **Tus tareas:** número, qué hay que hacer y estado.

Si un apartado está vacío, se dice en una línea. Si no existe el documento de tareas, también.
