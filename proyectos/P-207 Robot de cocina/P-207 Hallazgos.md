---
tipo: documento
proyecto: "[[P-207 Robot de cocina]]"
departamento:
version: 1
original: "[[CLING-cartera-40-productos.xlsx]]"
---

Hallazgos sobre los requisitos de [[P-207 Requisitos]].

## Abiertos

| Hallazgo | Requisito | Frase | Tipo | Gravedad | Dónde | Qué se ve | Pregunta | Lo vio | Abierto |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| H-03 | R-04 | R-04 no dice en qué condiciones se mide | Hueco | Corregir | diseño, 4.1 | No consta la temperatura del laboratorio ni la tensión de alimentación. | ¿En qué condiciones se da por bueno? | Electrónica | 2025-12-30 |
| H-04 | R-05 | R-05 cumple con un margen del 2,5 % | Duda técnica | Corregir | diseño, 4.3 | La medida es 0,39 mm y el límite, 0,4 mm. | ¿Basta ese margen con el producto envejecido? | Diseño mecánico | 2026-10-19 |
| H-14 | R-20 | No se sabe cómo envejece lo que pide R-20 | Duda técnica | Corregir | diseño, 6.2 | Todas las medidas son de muestras nuevas. | ¿Hace falta medirlo después del ensayo de vida? | Calidad | 2026-04-25 |
| H-15 | R-20 | El manual redondea el dato de R-20 | Contradicción | Observación | diseño, 6.2 | El manual dice «unos 90 %» y el requisito, 90 %. | ¿Se pone el valor exacto en el manual? | Software | 2026-01-22 |

## Cerrados

| Hallazgo | Requisito | Frase | Tipo | Gravedad | Dónde | Qué se ve | Pregunta | Lo vio | Abierto | Decisión | Decide | Cerrado |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| H-01 | R-01 | Falta la tolerancia de «Etiqueta de características» | Hueco | Corregir | diseño, 4.2 | El plano da la medida nominal y deja la tolerancia en blanco. | ¿Qué tolerancia admite el montaje? | Compras | 2026-08-23 | Se cambia el requisito | Calidad | 2026-08-24 |
| H-02 | R-03 | Falta la tolerancia de «Carcasa superior» | Hueco | Corregir | diseño, 4.5 | El plano da la medida nominal y deja la tolerancia en blanco. | ¿Qué tolerancia admite el montaje? | Calidad | 2026-09-12 | Se acepta | Compras | 2026-10-26 |
| H-05 | R-06 | R-06 no dice en qué condiciones se mide | Hueco | Corregir | diseño, 4.4 | No consta la temperatura del laboratorio ni la tensión de alimentación. | ¿En qué condiciones se da por bueno? | Electrónica | 2025-12-14 | Se acepta | Compras | 2026-01-13 |
| H-06 | R-07 | El precio de «Etiqueta de características» está sin confirmar | Hueco | Observación | diseño, 4.1 | Los 0,34 € salen de una oferta sin fecha. | ¿Quién pide una oferta nueva? | Diseño mecánico | 2026-03-25 | Se acepta | Diseño mecánico | 2026-05-03 |
| H-07 | R-08 | El plano y R-08 no dicen lo mismo | Contradicción | Corregir | diseño, 4.3 | El requisito pide 20 N y el plano lleva 25 N. | ¿Cuál de los dos manda? | Software | 2026-04-22 | Se acepta | Calidad | 2026-06-21 |
| H-08 | R-10 | No se sabe cómo envejece lo que pide R-10 | Duda técnica | Corregir | diseño, 5.4 | Todas las medidas son de muestras nuevas. | ¿Hace falta medirlo después del ensayo de vida? | Calidad | 2026-04-12 | Se cambia el requisito | Compras | 2026-05-14 |
| H-09 | R-12 | El plano y R-12 no dicen lo mismo | Contradicción | Corregir | diseño, 5.5 | El requisito pide 120 s y el plano lleva 96 s. | ¿Cuál de los dos manda? | Calidad | 2026-04-03 | Se cambia el diseño | Calidad | 2026-05-15 |
| H-10 | R-16 | El precio de «Regulador de 12 V» está sin confirmar | Hueco | Observación | diseño, 6.4 | Los 3,7 € salen de una oferta sin fecha. | ¿Quién pide una oferta nueva? | Electrónica | 2026-02-08 | Se cambia el diseño | Electrónica | 2026-04-10 |
| H-11 | R-16 | El plano y R-16 no dicen lo mismo | Contradicción | Corregir | diseño, 6.4 | El requisito pide 0,1 Ω y el plano lleva 0,11 Ω. | ¿Cuál de los dos manda? | Electrónica | 2026-04-29 | Se acepta | Compras | 2026-05-22 |
| H-12 | R-18 | R-18 no dice en qué condiciones se mide | Hueco | Corregir | diseño, 6.3 | No consta la temperatura del laboratorio ni la tensión de alimentación. | ¿En qué condiciones se da por bueno? | Software | 2026-06-16 | Se cambia el requisito | Software | 2026-07-23 |
| H-13 | R-19 | El precio de «Relé de 12 V» está sin confirmar | Hueco | Observación | diseño, 6.1 | Los 10,71 € salen de una oferta sin fecha. | ¿Quién pide una oferta nueva? | Electrónica | 2026-01-23 | Se acepta | Diseño mecánico | 2026-02-18 |
| H-16 | R-25 | El manual redondea el dato de R-25 | Contradicción | Observación | diseño, 7.6 | El manual dice «unos 80 %» y el requisito, 80 %. | ¿Se pone el valor exacto en el manual? | Compras | 2026-08-16 | Se cambia el diseño | Diseño mecánico | 2026-09-24 |
| H-17 | R-28 | La cantidad de «Microcontrolador de 8 bits» no coincide | Contradicción | Corregir | diseño, 8.3 | La lista de piezas lleva 1 y el diseño habla de 2. | ¿Se corrige la lista o el diseño? | Compras | 2026-04-23 | Se acepta | Compras | 2026-07-06 |
| H-18 | R-31 | La cantidad de «Fusible térmico» no coincide | Contradicción | Corregir | diseño, 9.2 | La lista de piezas lleva 1 y el diseño habla de 3. | ¿Se corrige la lista o el diseño? | Software | 2026-03-26 | Se cambia el diseño | Diseño mecánico | 2026-05-17 |
| H-19 | R-32 | El plano y R-32 no dicen lo mismo | Contradicción | Corregir | diseño, 9.1 | El requisito pide 4 ref. y el plano lleva 3,2 ref.. | ¿Cuál de los dos manda? | Diseño mecánico | 2026-09-24 | Se acepta | Calidad | 2026-11-25 |
| H-20 | R-33 | La cantidad de «Cable de red con clavija» no coincide | Contradicción | Corregir | diseño, 10.5 | La lista de piezas lleva 1 y el diseño habla de 2. | ¿Se corrige la lista o el diseño? | Compras | 2026-11-08 | Se cambia el requisito | Compras | 2026-12-11 |
| H-21 | R-35 | R-35 no dice en qué condiciones se mide | Hueco | Corregir | diseño, 10.6 | No consta la temperatura del laboratorio ni la tensión de alimentación. | ¿En qué condiciones se da por bueno? | Diseño mecánico | 2026-06-02 | Se cambia el requisito | Software | 2026-08-04 |

## Puntos abiertos

- Hallazgos abiertos: 4 de 21.
- La columna «Dónde» remite a un documento de diseño que no está en `material`.

## Historial

| Versión | Fecha | Qué cambia | Propuesta |
| ------- | ----- | ---------- | --------- |
| 1       | 2026-12-17 | Primera versión, sacada de la hoja «Hallazgos» en el original |           |
