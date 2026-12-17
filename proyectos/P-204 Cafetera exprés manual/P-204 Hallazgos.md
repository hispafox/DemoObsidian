---
tipo: documento
proyecto: "[[P-204 Cafetera exprés manual]]"
departamento:
version: 1
original: "[[CLING-cartera-40-productos.xlsx]]"
---

Hallazgos sobre los requisitos de [[P-204 Requisitos]].

## Abiertos

| Hallazgo | Requisito | Frase | Tipo | Gravedad | Dónde | Qué se ve | Pregunta | Lo vio | Abierto |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| H-04 | R-06 | La cantidad de «Carcasa inferior» no coincide | Contradicción | Corregir | diseño, 4.1 | La lista de piezas lleva 1 y el diseño habla de 3. | ¿Se corrige la lista o el diseño? | Calidad | 2026-02-27 |
| H-05 | R-07 | Falta la tolerancia de «Diodo rectificador» | Hueco | Corregir | diseño, 4.2 | El plano da la medida nominal y deja la tolerancia en blanco. | ¿Qué tolerancia admite el montaje? | Calidad | 2026-11-29 |
| H-12 | R-20 | No se sabe cómo envejece lo que pide R-20 | Duda técnica | Corregir | diseño, 6.4 | Todas las medidas son de muestras nuevas. | ¿Hace falta medirlo después del ensayo de vida? | Calidad | 2026-08-18 |
| H-13 | R-21 | El manual redondea el dato de R-21 | Contradicción | Observación | diseño, 7.4 | El manual dice «unos 150 ms» y el requisito, 150 ms. | ¿Se pone el valor exacto en el manual? | Software | 2026-11-04 |
| H-16 | R-24 | El manual redondea el dato de R-24 | Contradicción | Observación | diseño, 7.1 | El manual dice «unos 2 °C» y el requisito, 1,5 °C. | ¿Se pone el valor exacto en el manual? | Software | 2026-08-28 |
| H-20 | R-35 | R-35 no dice en qué condiciones se mide | Hueco | Corregir | diseño, 10.5 | No consta la temperatura del laboratorio ni la tensión de alimentación. | ¿En qué condiciones se da por bueno? | Compras | 2026-02-11 |

## Cerrados

| Hallazgo | Requisito | Frase | Tipo | Gravedad | Dónde | Qué se ve | Pregunta | Lo vio | Abierto | Decisión | Decide | Cerrado |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| H-01 | R-01 | R-01 no dice en qué condiciones se mide | Hueco | Corregir | diseño, 4.6 | No consta la temperatura del laboratorio ni la tensión de alimentación. | ¿En qué condiciones se da por bueno? | Electrónica | 2026-02-21 | Se acepta | Electrónica | 2026-03-30 |
| H-02 | R-01 | El plano y R-01 no dicen lo mismo | Contradicción | Corregir | diseño, 4.6 | El requisito pide 4,8 kg y el plano lleva 4,32 kg. | ¿Cuál de los dos manda? | Software | 2026-01-24 | Se cambia el diseño | Compras | 2026-03-12 |
| H-03 | R-04 | No se sabe cómo envejece lo que pide R-04 | Duda técnica | Corregir | diseño, 4.6 | Todas las medidas son de muestras nuevas. | ¿Hace falta medirlo después del ensayo de vida? | Diseño mecánico | 2026-06-27 | Se cambia el diseño | Software | 2026-07-07 |
| H-06 | R-08 | No se sabe cómo envejece lo que pide R-08 | Duda técnica | Corregir | diseño, 4.4 | Todas las medidas son de muestras nuevas. | ¿Hace falta medirlo después del ensayo de vida? | Software | 2026-05-15 | Se acepta | Electrónica | 2026-05-31 |
| H-07 | R-09 | No se sabe cómo envejece lo que pide R-09 | Duda técnica | Bloquea | diseño, 5.1 | Todas las medidas son de muestras nuevas. | ¿Hace falta medirlo después del ensayo de vida? | Electrónica | 2026-04-29 | Se acepta | Compras | 2026-05-04 |
| H-08 | R-11 | El manual redondea el dato de R-11 | Contradicción | Observación | diseño, 5.3 | El manual dice «unos 75 °C» y el requisito, 75 °C. | ¿Se pone el valor exacto en el manual? | Calidad | 2026-10-13 | Se cambia el requisito | Calidad | 2026-11-17 |
| H-09 | R-18 | No se sabe cómo envejece lo que pide R-18 | Duda técnica | Corregir | diseño, 6.2 | Todas las medidas son de muestras nuevas. | ¿Hace falta medirlo después del ensayo de vida? | Software | 2026-06-12 | Se cambia el diseño | Electrónica | 2026-07-20 |
| H-10 | R-19 | No se sabe cómo envejece lo que pide R-19 | Duda técnica | Corregir | diseño, 6.1 | Todas las medidas son de muestras nuevas. | ¿Hace falta medirlo después del ensayo de vida? | Compras | 2026-02-13 | Se cambia el requisito | Diseño mecánico | 2026-02-15 |
| H-11 | R-20 | El plano y R-20 no dicen lo mismo | Contradicción | Corregir | diseño, 6.4 | El requisito pide 90 % y el plano lleva 81 %. | ¿Cuál de los dos manda? | Software | 2026-09-21 | Se acepta | Compras | 2026-10-24 |
| H-14 | R-22 | Falta la tolerancia de «Conector de cuatro vías» | Hueco | Corregir | diseño, 7.6 | El plano da la medida nominal y deja la tolerancia en blanco. | ¿Qué tolerancia admite el montaje? | Electrónica | 2026-09-28 | Se acepta | Software | 2026-10-09 |
| H-15 | R-23 | No se sabe cómo envejece lo que pide R-23 | Duda técnica | Corregir | diseño, 7.4 | Todas las medidas son de muestras nuevas. | ¿Hace falta medirlo después del ensayo de vida? | Calidad | 2025-12-16 | Se cambia el requisito | Software | 2026-01-14 |
| H-17 | R-25 | «Soporte de chapa plegada» depende de un solo proveedor | Duda técnica | Observación | diseño, 7.6 | Solo la sirve Estampados Valdelagua, en 20 días. | ¿Se busca una segunda fuente? | Compras | 2026-08-06 | Se cambia el requisito | Compras | 2026-08-27 |
| H-18 | R-33 | El precio de «LED indicador» está sin confirmar | Hueco | Observación | diseño, 10.5 | Los 0,13 € salen de una oferta sin fecha. | ¿Quién pide una oferta nueva? | Compras | 2026-10-16 | Se cambia el requisito | Software | 2026-11-22 |
| H-19 | R-34 | El plano y R-34 no dicen lo mismo | Contradicción | Corregir | diseño, 10.6 | El requisito pide 50 pasadas y el plano lleva 55 pasadas. | ¿Cuál de los dos manda? | Electrónica | 2026-08-31 | Se acepta | Electrónica | 2026-09-29 |
| H-21 | R-35 | El plano y R-35 no dicen lo mismo | Contradicción | Corregir | diseño, 10.5 | El requisito pide 10 años y el plano lleva 12,5 años. | ¿Cuál de los dos manda? | Diseño mecánico | 2026-08-16 | Se acepta | Compras | 2026-10-26 |

## Puntos abiertos

- Hallazgos abiertos: 6 de 21.
- La columna «Dónde» remite a un documento de diseño que no está en `material`.

## Historial

| Versión | Fecha | Qué cambia | Propuesta |
| ------- | ----- | ---------- | --------- |
| 1       | 2026-12-17 | Primera versión, sacada de la hoja «Hallazgos» en el original |           |
