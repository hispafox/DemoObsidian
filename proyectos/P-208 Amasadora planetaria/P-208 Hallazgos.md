---
tipo: documento
proyecto: "[[P-208 Amasadora planetaria]]"
departamento:
version: 1
original: "[[CLING-cartera-40-productos.xlsx]]"
---

Hallazgos sobre los requisitos de [[P-208 Requisitos]].

## Abiertos

| Hallazgo | Requisito | Frase | Tipo | Gravedad | Dónde | Qué se ve | Pregunta | Lo vio | Abierto |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| H-07 | R-04 | El manual redondea el dato de R-04 | Contradicción | Observación | diseño, 4.1 | El manual dice «unos 2 mm» y el requisito, 1,5 mm. | ¿Se pone el valor exacto en el manual? | Software | 2026-09-22 |
| H-09 | R-09 | «Caja de cartón» depende de un solo proveedor | Duda técnica | Observación | diseño, 5.3 | Solo la sirve Embalajes Las Tres Cruces, en 25 días. | ¿Se busca una segunda fuente? | Compras | 2026-09-27 |
| H-10 | R-10 | R-10 cumple con un margen del 4,8 % | Duda técnica | Corregir | diseño, 5.4 | La medida es 41,91 °C y el límite, 40 °C. | ¿Basta ese margen con el producto envejecido? | Compras | 2026-09-09 |
| H-12 | R-12 | R-12 no dice en qué condiciones se mide | Hueco | Corregir | diseño, 5.4 | No consta la temperatura del laboratorio ni la tensión de alimentación. | ¿En qué condiciones se da por bueno? | Electrónica | 2026-09-10 |
| H-17 | R-20 | Falta la tolerancia de «Carcasa inferior» | Hueco | Corregir | diseño, 6.4 | El plano da la medida nominal y deja la tolerancia en blanco. | ¿Qué tolerancia admite el montaje? | Calidad | 2026-11-26 |
| H-23 | R-31 | R-31 no dice en qué condiciones se mide | Hueco | Corregir | diseño, 9.1 | No consta la temperatura del laboratorio ni la tensión de alimentación. | ¿En qué condiciones se da por bueno? | Software | 2026-10-28 |

## Cerrados

| Hallazgo | Requisito | Frase | Tipo | Gravedad | Dónde | Qué se ve | Pregunta | Lo vio | Abierto | Decisión | Decide | Cerrado |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| H-01 | R-01 | El precio de «Soporte de chapa plegada» está sin confirmar | Hueco | Observación | diseño, 4.1 | Los 6,16 € salen de una oferta sin fecha. | ¿Quién pide una oferta nueva? | Software | 2026-09-28 | Se cambia el requisito | Compras | 2026-10-17 |
| H-02 | R-01 | Falta la tolerancia de «Varistor» | Hueco | Corregir | diseño, 4.1 | El plano da la medida nominal y deja la tolerancia en blanco. | ¿Qué tolerancia admite el montaje? | Calidad | 2026-09-02 | Se cambia el diseño | Compras | 2026-09-06 |
| H-03 | R-02 | Falta la tolerancia de «Eje de acero de 6 mm» | Hueco | Corregir | diseño, 4.3 | El plano da la medida nominal y deja la tolerancia en blanco. | ¿Qué tolerancia admite el montaje? | Diseño mecánico | 2026-11-09 | Se cambia el diseño | Compras | 2026-11-11 |
| H-04 | R-03 | R-03 no dice en qué condiciones se mide | Hueco | Corregir | diseño, 4.6 | No consta la temperatura del laboratorio ni la tensión de alimentación. | ¿En qué condiciones se da por bueno? | Compras | 2026-10-26 | Se cambia el requisito | Electrónica | 2026-11-07 |
| H-05 | R-03 | R-03 cumple con un margen del 6 % | Duda técnica | Corregir | diseño, 4.6 | La medida es 953,98 N y el límite, 900 N. | ¿Basta ese margen con el producto envejecido? | Software | 2026-11-25 | Se cambia el diseño | Diseño mecánico | 2026-12-11 |
| H-06 | R-04 | La cantidad de «Regulador de 5 V» no coincide | Contradicción | Corregir | diseño, 4.1 | La lista de piezas lleva 1 y el diseño habla de 3. | ¿Se corrige la lista o el diseño? | Diseño mecánico | 2026-12-08 | Se cambia el diseño | Electrónica | 2026-12-11 |
| H-08 | R-08 | R-08 no dice en qué condiciones se mide | Hueco | Corregir | diseño, 4.1 | No consta la temperatura del laboratorio ni la tensión de alimentación. | ¿En qué condiciones se da por bueno? | Electrónica | 2026-10-01 | Se acepta | Diseño mecánico | 2026-10-21 |
| H-11 | R-11 | R-11 no dice en qué condiciones se mide | Hueco | Corregir | diseño, 5.2 | No consta la temperatura del laboratorio ni la tensión de alimentación. | ¿En qué condiciones se da por bueno? | Diseño mecánico | 2026-11-13 | Se cambia el diseño | Electrónica | 2026-11-19 |
| H-13 | R-14 | R-14 no cumple en la muestra M03 | Duda técnica | Bloquea | diseño, 6.2 | La medida es 0,56 W y el límite, 0,5 W. | ¿Ha fallado la muestra, el método o el diseño? | Diseño mecánico | 2026-12-04 | Se cambia el requisito | Software | 2026-12-11 |
| H-14 | R-18 | Falta la tolerancia de «Placa de control» | Hueco | Corregir | diseño, 6.3 | El plano da la medida nominal y deja la tolerancia en blanco. | ¿Qué tolerancia admite el montaje? | Diseño mecánico | 2026-09-16 | Se cambia el diseño | Compras | 2026-10-04 |
| H-15 | R-18 | No se sabe cómo envejece lo que pide R-18 | Duda técnica | Corregir | diseño, 6.3 | Todas las medidas son de muestras nuevas. | ¿Hace falta medirlo después del ensayo de vida? | Diseño mecánico | 2026-12-11 | Se acepta | Electrónica | 2026-12-11 |
| H-16 | R-19 | El manual redondea el dato de R-19 | Contradicción | Observación | diseño, 6.6 | El manual dice «unos 20 °C» y el requisito, 20 °C. | ¿Se pone el valor exacto en el manual? | Software | 2026-09-14 | Se acepta | Software | 2026-10-03 |
| H-18 | R-24 | R-24 no cumple en la muestra M04 | Duda técnica | Bloquea | diseño, 7.1 | La medida es 1,68 °C y el límite, 1,5 °C. | ¿Ha fallado la muestra, el método o el diseño? | Software | 2026-09-12 | Se cambia el diseño | Compras | 2026-11-24 |
| H-19 | R-24 | R-24 no cumple en la muestra M04 | Duda técnica | Bloquea | diseño, 7.1 | La medida es 1,68 °C y el límite, 1,5 °C. | ¿Ha fallado la muestra, el método o el diseño? | Calidad | 2026-09-20 | Se acepta | Electrónica | 2026-11-25 |
| H-20 | R-25 | El manual redondea el dato de R-25 | Contradicción | Observación | diseño, 7.2 | El manual dice «unos 80 %» y el requisito, 80 %. | ¿Se pone el valor exacto en el manual? | Calidad | 2026-09-19 | Se cambia el requisito | Electrónica | 2026-10-24 |
| H-21 | R-25 | El manual redondea el dato de R-25 | Contradicción | Observación | diseño, 7.2 | El manual dice «unos 80 %» y el requisito, 80 %. | ¿Se pone el valor exacto en el manual? | Diseño mecánico | 2026-09-03 | Se cambia el requisito | Calidad | 2026-10-13 |
| H-22 | R-28 | El plano y R-28 no dicen lo mismo | Contradicción | Corregir | diseño, 8.2 | El requisito pide 10 min y el plano lleva 8 min. | ¿Cuál de los dos manda? | Electrónica | 2026-10-06 | Se cambia el diseño | Electrónica | 2026-12-08 |

## Puntos abiertos

- Hallazgos abiertos: 6 de 23.
- La columna «Dónde» remite a un documento de diseño que no está en `material`.

## Historial

| Versión | Fecha | Qué cambia | Propuesta |
| ------- | ----- | ---------- | --------- |
| 1       | 2026-12-17 | Primera versión, sacada de la hoja «Hallazgos» en el original |           |
