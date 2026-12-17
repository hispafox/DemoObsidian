---
tipo: documento
proyecto: "[[P-209 Exprimidor eléctrico]]"
departamento:
version: 1
original: "[[CLING-cartera-40-productos.xlsx]]"
---

Hallazgos sobre los requisitos de [[P-209 Requisitos]].

## Abiertos

| Hallazgo | Requisito | Frase | Tipo | Gravedad | Dónde | Qué se ve | Pregunta | Lo vio | Abierto |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| H-02 | R-02 | Falta la tolerancia de «Etiqueta de características» | Hueco | Corregir | diseño, 4.6 | El plano da la medida nominal y deja la tolerancia en blanco. | ¿Qué tolerancia admite el montaje? | Software | 2026-09-01 |
| H-17 | R-32 | El manual redondea el dato de R-32 | Contradicción | Observación | diseño, 9.1 | El manual dice «unos 4 ref.» y el requisito, 4 ref.. | ¿Se pone el valor exacto en el manual? | Diseño mecánico | 2026-08-30 |
| H-18 | R-34 | Falta la tolerancia de «LED indicador» | Hueco | Corregir | diseño, 10.5 | El plano da la medida nominal y deja la tolerancia en blanco. | ¿Qué tolerancia admite el montaje? | Software | 2026-09-08 |
| H-19 | R-35 | El plano y R-35 no dicen lo mismo | Contradicción | Corregir | diseño, 10.5 | El requisito pide 10 años y el plano lleva 8 años. | ¿Cuál de los dos manda? | Compras | 2026-11-09 |
| H-20 | R-35 | R-35 cumple con un margen del 0 % | Duda técnica | Corregir | diseño, 10.5 | La medida es 10 años y el límite, 10 años. | ¿Basta ese margen con el producto envejecido? | Calidad | 2026-03-13 |

## Cerrados

| Hallazgo | Requisito | Frase | Tipo | Gravedad | Dónde | Qué se ve | Pregunta | Lo vio | Abierto | Decisión | Decide | Cerrado |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| H-01 | R-01 | No se sabe cómo envejece lo que pide R-01 | Duda técnica | Corregir | diseño, 4.4 | Todas las medidas son de muestras nuevas. | ¿Hace falta medirlo después del ensayo de vida? | Calidad | 2026-04-26 | Se cambia el diseño | Calidad | 2026-05-15 |
| H-03 | R-04 | R-04 cumple con un margen del 3,3 % | Duda técnica | Corregir | diseño, 4.6 | La medida es 1,45 mm y el límite, 1,5 mm. | ¿Basta ese margen con el producto envejecido? | Electrónica | 2026-10-27 | Se cambia el requisito | Software | 2026-11-02 |
| H-04 | R-04 | El manual redondea el dato de R-04 | Contradicción | Observación | diseño, 4.6 | El manual dice «unos 2 mm» y el requisito, 1,5 mm. | ¿Se pone el valor exacto en el manual? | Diseño mecánico | 2026-04-09 | Se cambia el diseño | Compras | 2026-05-01 |
| H-05 | R-05 | No se sabe cómo envejece lo que pide R-05 | Duda técnica | Corregir | diseño, 4.3 | Todas las medidas son de muestras nuevas. | ¿Hace falta medirlo después del ensayo de vida? | Diseño mecánico | 2026-04-30 | Se cambia el requisito | Electrónica | 2026-05-13 |
| H-06 | R-05 | R-05 no dice en qué condiciones se mide | Hueco | Corregir | diseño, 4.3 | No consta la temperatura del laboratorio ni la tensión de alimentación. | ¿En qué condiciones se da por bueno? | Diseño mecánico | 2026-03-18 | Se cambia el requisito | Software | 2026-05-19 |
| H-07 | R-06 | «Placa de control» depende de un solo proveedor | Duda técnica | Observación | diseño, 4.6 | Solo la sirve Sensores Altozano, en 45 días. | ¿Se busca una segunda fuente? | Compras | 2026-05-26 | Se cambia el diseño | Compras | 2026-05-27 |
| H-08 | R-07 | R-07 no dice en qué condiciones se mide | Hueco | Corregir | diseño, 4.3 | No consta la temperatura del laboratorio ni la tensión de alimentación. | ¿En qué condiciones se da por bueno? | Diseño mecánico | 2026-10-20 | Se cambia el diseño | Diseño mecánico | 2026-12-11 |
| H-09 | R-17 | La cantidad de «Regulador de 5 V» no coincide | Contradicción | Corregir | diseño, 6.2 | La lista de piezas lleva 1 y el diseño habla de 2. | ¿Se corrige la lista o el diseño? | Software | 2026-10-01 | Se cambia el requisito | Compras | 2026-12-11 |
| H-10 | R-20 | La cantidad de «Varistor» no coincide | Contradicción | Corregir | diseño, 6.1 | La lista de piezas lleva 1 y el diseño habla de 3. | ¿Se corrige la lista o el diseño? | Diseño mecánico | 2026-09-26 | Se cambia el diseño | Calidad | 2026-09-29 |
| H-11 | R-21 | El precio de «LED indicador» está sin confirmar | Hueco | Observación | diseño, 7.6 | Los 0,02 € salen de una oferta sin fecha. | ¿Quién pide una oferta nueva? | Software | 2026-07-05 | Se cambia el diseño | Calidad | 2026-08-13 |
| H-12 | R-27 | La cantidad de «Condensador electrolítico» no coincide | Contradicción | Corregir | diseño, 8.6 | La lista de piezas lleva 4 y el diseño habla de 5. | ¿Se corrige la lista o el diseño? | Calidad | 2026-09-20 | Se cambia el requisito | Calidad | 2026-11-17 |
| H-13 | R-28 | El plano y R-28 no dicen lo mismo | Contradicción | Corregir | diseño, 8.6 | El requisito pide 10 min y el plano lleva 8 min. | ¿Cuál de los dos manda? | Electrónica | 2026-05-02 | Se acepta | Calidad | 2026-07-05 |
| H-14 | R-29 | R-29 cumple con un margen del 5 % | Duda técnica | Corregir | diseño, 8.5 | La medida es 31,5 min y el límite, 30 min. | ¿Basta ese margen con el producto envejecido? | Electrónica | 2026-05-06 | Se acepta | Diseño mecánico | 2026-06-18 |
| H-15 | R-29 | R-29 no dice en qué condiciones se mide | Hueco | Corregir | diseño, 8.5 | No consta la temperatura del laboratorio ni la tensión de alimentación. | ¿En qué condiciones se da por bueno? | Software | 2026-03-23 | Se cambia el requisito | Diseño mecánico | 2026-05-12 |
| H-16 | R-32 | El manual redondea el dato de R-32 | Contradicción | Observación | diseño, 9.1 | El manual dice «unos 4 ref.» y el requisito, 4 ref.. | ¿Se pone el valor exacto en el manual? | Electrónica | 2026-09-28 | Se acepta | Diseño mecánico | 2026-11-13 |

## Puntos abiertos

- Hallazgos abiertos: 5 de 20.
- La columna «Dónde» remite a un documento de diseño que no está en `material`.

## Historial

| Versión | Fecha | Qué cambia | Propuesta |
| ------- | ----- | ---------- | --------- |
| 1       | 2026-12-17 | Primera versión, sacada de la hoja «Hallazgos» en el original |           |
