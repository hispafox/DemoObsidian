---
tipo: documento
proyecto: "[[P-225 Aspiradora de trineo]]"
departamento:
version: 1
original: "[[CLING-cartera-40-productos.xlsx]]"
---

Hallazgos sobre los requisitos de [[P-225 Requisitos]].

## Abiertos

| Hallazgo | Requisito | Frase | Tipo | Gravedad | Dónde | Qué se ve | Pregunta | Lo vio | Abierto |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| H-08 | R-18 | El manual redondea el dato de R-18 | Contradicción | Observación | diseño, 6.1 | El manual dice «unos 50 mV» y el requisito, 50 mV. | ¿Se pone el valor exacto en el manual? | Electrónica | 2025-07-11 |
| H-10 | R-20 | El manual redondea el dato de R-20 | Contradicción | Observación | diseño, 6.5 | El manual dice «unos 90 %» y el requisito, 90 %. | ¿Se pone el valor exacto en el manual? | Calidad | 2025-07-07 |
| H-12 | R-22 | El plano y R-22 no dicen lo mismo | Contradicción | Corregir | diseño, 7.1 | El requisito pide 500 ms y el plano lleva 450 ms. | ¿Cuál de los dos manda? | Electrónica | 2026-08-27 |

## Cerrados

| Hallazgo | Requisito | Frase | Tipo | Gravedad | Dónde | Qué se ve | Pregunta | Lo vio | Abierto | Decisión | Decide | Cerrado |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| H-01 | R-03 | «Casquillo de bronce» depende de un solo proveedor | Duda técnica | Observación | diseño, 4.4 | Solo la sirve Aceros Montequinto, en 45 días. | ¿Se busca una segunda fuente? | Electrónica | 2026-02-12 | Se acepta | Diseño mecánico | 2026-04-13 |
| H-02 | R-04 | El plano y R-04 no dicen lo mismo | Contradicción | Corregir | diseño, 4.4 | El requisito pide 1,5 mm y el plano lleva 1,2 mm. | ¿Cuál de los dos manda? | Diseño mecánico | 2025-11-14 | Se cambia el diseño | Electrónica | 2026-01-17 |
| H-03 | R-10 | R-10 no dice en qué condiciones se mide | Hueco | Corregir | diseño, 5.6 | No consta la temperatura del laboratorio ni la tensión de alimentación. | ¿En qué condiciones se da por bueno? | Software | 2026-02-22 | Se acepta | Electrónica | 2026-04-24 |
| H-04 | R-10 | La cantidad de «Casquillo de bronce» no coincide | Contradicción | Corregir | diseño, 5.6 | La lista de piezas lleva 2 y el diseño habla de 3. | ¿Se corrige la lista o el diseño? | Calidad | 2026-02-18 | Se cambia el diseño | Diseño mecánico | 2026-05-03 |
| H-05 | R-11 | El plano y R-11 no dicen lo mismo | Contradicción | Corregir | diseño, 5.6 | El requisito pide 75 °C y el plano lleva 60 °C. | ¿Cuál de los dos manda? | Calidad | 2025-08-23 | Se cambia el requisito | Electrónica | 2025-10-07 |
| H-06 | R-11 | La cantidad de «Pulsador» no coincide | Contradicción | Corregir | diseño, 5.6 | La lista de piezas lleva 3 y el diseño habla de 5. | ¿Se corrige la lista o el diseño? | Electrónica | 2026-05-28 | Se cambia el diseño | Calidad | 2026-07-13 |
| H-07 | R-17 | El precio de «Pie de goma» está sin confirmar | Hueco | Observación | diseño, 6.5 | Los 0,14 € salen de una oferta sin fecha. | ¿Quién pide una oferta nueva? | Software | 2025-04-15 | Se cambia el diseño | Software | 2025-06-11 |
| H-09 | R-18 | El manual redondea el dato de R-18 | Contradicción | Observación | diseño, 6.1 | El manual dice «unos 50 mV» y el requisito, 50 mV. | ¿Se pone el valor exacto en el manual? | Software | 2026-09-02 | Se cambia el requisito | Electrónica | 2026-10-19 |
| H-11 | R-21 | La cantidad de «Diodo rectificador» no coincide | Contradicción | Corregir | diseño, 7.4 | La lista de piezas lleva 4 y el diseño habla de 5. | ¿Se corrige la lista o el diseño? | Compras | 2026-03-03 | Se cambia el diseño | Electrónica | 2026-04-15 |
| H-13 | R-23 | «Muelle de retorno» depende de un solo proveedor | Duda técnica | Observación | diseño, 7.2 | Solo la sirve Inyección Costa Brava Sur, en 12 días. | ¿Se busca una segunda fuente? | Compras | 2025-06-28 | Se acepta | Electrónica | 2025-08-27 |
| H-14 | R-24 | El manual redondea el dato de R-24 | Contradicción | Observación | diseño, 7.4 | El manual dice «unos 2 °C» y el requisito, 1,5 °C. | ¿Se pone el valor exacto en el manual? | Diseño mecánico | 2026-06-03 | Se cambia el diseño | Diseño mecánico | 2026-07-27 |
| H-15 | R-26 | El precio de «Tornillo M3 × 8» está sin confirmar | Hueco | Observación | diseño, 8.1 | Los 0,08 € salen de una oferta sin fecha. | ¿Quién pide una oferta nueva? | Electrónica | 2025-08-06 | Se cambia el diseño | Diseño mecánico | 2025-09-19 |
| H-16 | R-28 | El plano y R-28 no dicen lo mismo | Contradicción | Corregir | diseño, 8.2 | El requisito pide 10 min y el plano lleva 11 min. | ¿Cuál de los dos manda? | Diseño mecánico | 2026-09-28 | Se cambia el requisito | Software | 2026-11-01 |
| H-17 | R-32 | No se sabe cómo envejece lo que pide R-32 | Duda técnica | Corregir | diseño, 9.1 | Todas las medidas son de muestras nuevas. | ¿Hace falta medirlo después del ensayo de vida? | Diseño mecánico | 2025-04-16 | Se acepta | Diseño mecánico | 2025-06-29 |
| H-18 | R-34 | R-34 no dice en qué condiciones se mide | Hueco | Corregir | diseño, 10.2 | No consta la temperatura del laboratorio ni la tensión de alimentación. | ¿En qué condiciones se da por bueno? | Diseño mecánico | 2025-03-27 | Se cambia el diseño | Electrónica | 2025-05-04 |
| H-19 | R-34 | El plano y R-34 no dicen lo mismo | Contradicción | Corregir | diseño, 10.2 | El requisito pide 50 pasadas y el plano lleva 45 pasadas. | ¿Cuál de los dos manda? | Diseño mecánico | 2026-03-07 | Se cambia el diseño | Software | 2026-05-06 |
| H-20 | R-35 | R-35 cumple con un margen del 0 % | Duda técnica | Corregir | diseño, 10.2 | La medida es 10 años y el límite, 10 años. | ¿Basta ese margen con el producto envejecido? | Electrónica | 2026-02-11 | Se acepta | Electrónica | 2026-04-27 |

## Puntos abiertos

- Hallazgos abiertos: 3 de 20.
- La columna «Dónde» remite a un documento de diseño que no está en `material`.

## Historial

| Versión | Fecha | Qué cambia | Propuesta |
| ------- | ----- | ---------- | --------- |
| 1       | 2026-12-17 | Primera versión, sacada de la hoja «Hallazgos» en el original |           |
