---
tipo: documento
proyecto: "[[P-205 Molinillo de café]]"
departamento:
version: 1
original: "[[CLING-cartera-40-productos.xlsx]]"
---

Hallazgos sobre los requisitos de [[P-205 Requisitos]].

## Abiertos

| Hallazgo | Requisito | Frase | Tipo | Gravedad | Dónde | Qué se ve | Pregunta | Lo vio | Abierto |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| H-02 | R-09 | El precio de «Relé de 12 V» está sin confirmar | Hueco | Observación | diseño, 5.1 | Los 0,65 € salen de una oferta sin fecha. | ¿Quién pide una oferta nueva? | Electrónica | 2026-07-04 |
| H-07 | R-20 | El precio de «Cable de red con clavija» está sin confirmar | Hueco | Observación | diseño, 6.4 | Los 1,41 € salen de una oferta sin fecha. | ¿Quién pide una oferta nueva? | Electrónica | 2025-08-12 |
| H-08 | R-24 | El plano y R-24 no dicen lo mismo | Contradicción | Corregir | diseño, 7.4 | El requisito pide 1,5 °C y el plano lleva 1,88 °C. | ¿Cuál de los dos manda? | Compras | 2025-03-17 |
| H-09 | R-24 | No se sabe cómo envejece lo que pide R-24 | Duda técnica | Corregir | diseño, 7.4 | Todas las medidas son de muestras nuevas. | ¿Hace falta medirlo después del ensayo de vida? | Electrónica | 2025-12-04 |
| H-11 | R-29 | No se sabe cómo envejece lo que pide R-29 | Duda técnica | Corregir | diseño, 8.5 | Todas las medidas son de muestras nuevas. | ¿Hace falta medirlo después del ensayo de vida? | Diseño mecánico | 2026-10-06 |
| H-14 | R-34 | El precio de «Placa de control» está sin confirmar | Hueco | Observación | diseño, 10.4 | Los 1,73 € salen de una oferta sin fecha. | ¿Quién pide una oferta nueva? | Electrónica | 2025-12-17 |

## Cerrados

| Hallazgo | Requisito | Frase | Tipo | Gravedad | Dónde | Qué se ve | Pregunta | Lo vio | Abierto | Decisión | Decide | Cerrado |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| H-01 | R-03 | No se sabe cómo envejece lo que pide R-03 | Duda técnica | Corregir | diseño, 4.4 | Todas las medidas son de muestras nuevas. | ¿Hace falta medirlo después del ensayo de vida? | Calidad | 2025-10-07 | Se acepta | Electrónica | 2025-11-14 |
| H-03 | R-15 | R-15 no dice en qué condiciones se mide | Hueco | Corregir | diseño, 6.3 | No consta la temperatura del laboratorio ni la tensión de alimentación. | ¿En qué condiciones se da por bueno? | Calidad | 2025-11-13 | Se cambia el requisito | Compras | 2025-12-29 |
| H-04 | R-17 | R-17 no dice en qué condiciones se mide | Hueco | Corregir | diseño, 6.4 | No consta la temperatura del laboratorio ni la tensión de alimentación. | ¿En qué condiciones se da por bueno? | Compras | 2025-05-18 | Se cambia el requisito | Electrónica | 2025-07-08 |
| H-05 | R-18 | No se sabe cómo envejece lo que pide R-18 | Duda técnica | Corregir | diseño, 6.5 | Todas las medidas son de muestras nuevas. | ¿Hace falta medirlo después del ensayo de vida? | Electrónica | 2025-02-14 | Se cambia el diseño | Compras | 2025-04-15 |
| H-06 | R-18 | R-18 cumple con un margen del 1,3 % | Duda técnica | Corregir | diseño, 6.5 | La medida es 49,37 mV y el límite, 50 mV. | ¿Basta ese margen con el producto envejecido? | Diseño mecánico | 2025-02-10 | Se acepta | Diseño mecánico | 2025-04-20 |
| H-10 | R-25 | R-25 no cumple en la muestra M01 | Duda técnica | Bloquea | diseño, 7.1 | La medida es 63,49 % y el límite, 80 %. | ¿Ha fallado la muestra, el método o el diseño? | Software | 2025-09-25 | Se cambia el requisito | Diseño mecánico | 2025-11-29 |
| H-12 | R-29 | El precio de «Carcasa inferior» está sin confirmar | Hueco | Observación | diseño, 8.5 | Los 0,96 € salen de una oferta sin fecha. | ¿Quién pide una oferta nueva? | Electrónica | 2026-10-22 | Se cambia el diseño | Software | 2026-12-11 |
| H-13 | R-31 | No se sabe cómo envejece lo que pide R-31 | Duda técnica | Corregir | diseño, 9.6 | Todas las medidas son de muestras nuevas. | ¿Hace falta medirlo después del ensayo de vida? | Software | 2025-09-02 | Se cambia el diseño | Software | 2025-10-19 |

## Puntos abiertos

- Hallazgos abiertos: 6 de 14.
- La columna «Dónde» remite a un documento de diseño que no está en `material`.

## Historial

| Versión | Fecha | Qué cambia | Propuesta |
| ------- | ----- | ---------- | --------- |
| 1       | 2026-12-17 | Primera versión, sacada de la hoja «Hallazgos» en el original |           |
