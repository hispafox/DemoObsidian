---
name: revisar-propuestas
description: Revisa las propuestas de cambio del vault contra los documentos del proyecto, dice con qué chocan y qué habría que volver a mirar, y recomienda adelante, falta un dato o descartar. Úsala con «revisa las propuestas», «revisa este cambio», «¿con qué choca?» o «¿se puede aprobar?». No decide ni aplica nada.
---

# Revisar propuestas

Recomienda; no decide. Solo escribe en la propuesta: el apartado «Revisión» y la propiedad `estado`. Los documentos, el resto de la propuesta, `decide`, `fecha_decision` y «Decisión» no se tocan.

## Cuáles se revisan

La que nombre la persona, o las de un proyecto si nombra el proyecto. Si no nombra ninguna, todas las que estén en `estado: propuesta` en `proyectos/*/cambios`. Si no hay ninguna, se dice y se acaba.

Una `revisada` se vuelve a revisar solo si lo piden, y la revisión nueva sustituye a la anterior. Las `aprobada`, `rechazada` y `aplicada` no se revisan.

## Pasos, con cada propuesta

1. **Comprobar el punto de partida.** El texto y los valores que la propuesta da como actuales tienen que seguir en el documento y la sección que cita.
2. **Buscar choques** en todos los documentos del proyecto, no solo en los que cita:
   - otros sitios con el valor antiguo, también escrito de otra forma (5 A, 5 amperios) o por su referencia (K1, P-101-R13);
   - requisitos, límites y cálculos que el valor nuevo incumple o deja sin validez;
   - otras propuestas sin aplicar que tocan lo mismo.
3. **Ver qué habría que volver a mirar:** cálculos, ensayos, precios, imágenes y documentos que dependen del que cambia, según «Quién depende de quién» en la ficha. También lo que la propuesta deja en «Lo que no hemos mirado». De cada punto se dice si frena la aprobación o puede esperar, y hasta cuándo. Si alguno la frena, la recomendación no puede ser «adelante».
4. **Recomendar** una de estas tres:
   - **Adelante:** no choca con nada, o lo que choca se arregla al aplicarla y está en la lista.
   - **Falta un dato:** no se puede saber si es correcta. Se dice qué dato falta y dónde o a quién pedirlo.
   - **Descartar:** incumple un requisito, parte de un dato equivocado o ya está resuelta.
5. **Escribir la «Revisión»** y poner `estado: revisada`, sea cual sea la recomendación.

## Qué se escribe en «Revisión»

```markdown
Revisada por Claude el <AAAA-MM-DD>.

**Recomendación: <adelante, falta un dato o descartar>.** <El motivo, en una frase.>

**Choca con:**

- <qué dice y por qué choca> ([[documento#sección]])

**Habría que volver a mirar:**

- **<Frena la aprobación, o puede esperar hasta cuándo>:** <qué y por qué> ([[documento#sección]])
```

Si no choca con nada, se escribe «Nada encontrado» y en qué documentos se ha buscado. Cada choque lleva su documento y su sección; lo que no se haya podido comprobar se dice, no se supone.

## Al acabar

Una línea por propuesta: enlace, recomendación y motivo. Se recuerda que decide una persona, con su nombre, y que después se usa `aplicar-cambio`.
