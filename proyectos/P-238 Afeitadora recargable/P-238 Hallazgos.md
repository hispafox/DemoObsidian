---
tipo: documento
proyecto: "[[P-238 Afeitadora recargable]]"
departamento:
version: 1
original: "[[CLING-cartera-40-productos.xlsx]]"
---

Hallazgos sobre los requisitos de [[P-238 Requisitos]].

## Abiertos

| Hallazgo | Requisito | Frase | Tipo | Gravedad | Dónde | Qué se ve | Pregunta | Lo vio | Abierto |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| H-01 | R-02 | Falta la tolerancia de «Muelle de retorno» | Hueco | Corregir | diseño, 4.5 | El plano da la medida nominal y deja la tolerancia en blanco. | ¿Qué tolerancia admite el montaje? | Compras | 2026-10-09 |
| H-05 | R-05 | Falta la tolerancia de «Diodo rectificador» | Hueco | Corregir | diseño, 4.5 | El plano da la medida nominal y deja la tolerancia en blanco. | ¿Qué tolerancia admite el montaje? | Calidad | 2026-09-17 |
| H-08 | R-08 | El precio de «Varistor» está sin confirmar | Hueco | Observación | diseño, 4.3 | Los 0,18 € salen de una oferta sin fecha. | ¿Quién pide una oferta nueva? | Calidad | 2025-08-06 |

## Cerrados

| Hallazgo | Requisito | Frase | Tipo | Gravedad | Dónde | Qué se ve | Pregunta | Lo vio | Abierto | Decisión | Decide | Cerrado |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| H-02 | R-03 | El precio de «Regulador de 12 V» está sin confirmar | Hueco | Observación | diseño, 4.3 | Los 0,24 € salen de una oferta sin fecha. | ¿Quién pide una oferta nueva? | Compras | 2026-06-13 | Se acepta | Software | 2026-07-16 |
| H-03 | R-04 | R-04 cumple con un margen del 2 % | Duda técnica | Corregir | diseño, 4.4 | La medida es 1,47 mm y el límite, 1,5 mm. | ¿Basta ese margen con el producto envejecido? | Electrónica | 2025-12-20 | Se cambia el requisito | Software | 2026-01-31 |
| H-04 | R-05 | R-05 no dice en qué condiciones se mide | Hueco | Corregir | diseño, 4.5 | No consta la temperatura del laboratorio ni la tensión de alimentación. | ¿En qué condiciones se da por bueno? | Software | 2026-02-18 | Se cambia el requisito | Software | 2026-03-16 |
| H-06 | R-07 | El manual redondea el dato de R-07 | Contradicción | Observación | diseño, 4.2 | El manual dice «unos 15000 ciclos» y el requisito, 15000 ciclos. | ¿Se pone el valor exacto en el manual? | Compras | 2025-07-24 | Se cambia el diseño | Software | 2025-09-27 |
| H-07 | R-07 | R-07 no dice en qué condiciones se mide | Hueco | Corregir | diseño, 4.2 | No consta la temperatura del laboratorio ni la tensión de alimentación. | ¿En qué condiciones se da por bueno? | Software | 2026-10-23 | Se cambia el diseño | Compras | 2026-12-10 |
| H-09 | R-08 | Falta la tolerancia de «Arandela dentada M4» | Hueco | Corregir | diseño, 4.3 | El plano da la medida nominal y deja la tolerancia en blanco. | ¿Qué tolerancia admite el montaje? | Software | 2025-11-27 | Se acepta | Diseño mecánico | 2025-11-29 |
| H-10 | R-10 | El precio de «Caja de cartón» está sin confirmar | Hueco | Observación | diseño, 5.2 | Los 0,45 € salen de una oferta sin fecha. | ¿Quién pide una oferta nueva? | Compras | 2026-05-16 | Se cambia el diseño | Electrónica | 2026-06-05 |
| H-11 | R-10 | R-10 no cumple en la muestra M04 | Duda técnica | Bloquea | diseño, 5.2 | La medida es 37,36 °C y el límite, 40 °C. | ¿Ha fallado la muestra, el método o el diseño? | Calidad | 2025-07-20 | Se cambia el diseño | Calidad | 2025-09-19 |
| H-12 | R-12 | La cantidad de «Pie de goma» no coincide | Contradicción | Corregir | diseño, 5.6 | La lista de piezas lleva 4 y el diseño habla de 5. | ¿Se corrige la lista o el diseño? | Calidad | 2026-11-29 | Se cambia el diseño | Diseño mecánico | 2026-12-11 |
| H-13 | R-15 | El plano y R-15 no dicen lo mismo | Contradicción | Corregir | diseño, 6.3 | El requisito pide 7 MΩ y el plano lleva 5,6 MΩ. | ¿Cuál de los dos manda? | Compras | 2026-02-04 | Se acepta | Electrónica | 2026-04-06 |
| H-14 | R-15 | No se sabe cómo envejece lo que pide R-15 | Duda técnica | Bloquea | diseño, 6.3 | Todas las medidas son de muestras nuevas. | ¿Hace falta medirlo después del ensayo de vida? | Calidad | 2026-03-27 | Se cambia el diseño | Software | 2026-04-02 |
| H-15 | R-19 | El manual redondea el dato de R-19 | Contradicción | Observación | diseño, 6.6 | El manual dice «unos 20 °C» y el requisito, 20 °C. | ¿Se pone el valor exacto en el manual? | Software | 2025-12-20 | Se cambia el diseño | Compras | 2026-01-01 |
| H-16 | R-23 | El manual redondea el dato de R-23 | Contradicción | Observación | diseño, 7.2 | El manual dice «unos 1000 eventos» y el requisito, 1000 eventos. | ¿Se pone el valor exacto en el manual? | Electrónica | 2025-10-14 | Se acepta | Electrónica | 2025-11-04 |
| H-17 | R-24 | «Conector de cuatro vías» depende de un solo proveedor | Duda técnica | Observación | diseño, 7.5 | Solo la sirve Conectores Brisamar, en 3 días. | ¿Se busca una segunda fuente? | Electrónica | 2026-04-12 | Se cambia el requisito | Electrónica | 2026-06-24 |
| H-18 | R-25 | R-25 no dice en qué condiciones se mide | Hueco | Corregir | diseño, 7.3 | No consta la temperatura del laboratorio ni la tensión de alimentación. | ¿En qué condiciones se da por bueno? | Electrónica | 2025-09-26 | Se acepta | Electrónica | 2025-11-29 |
| H-19 | R-26 | R-26 no cumple en la muestra M01 | Duda técnica | Bloquea | diseño, 8.2 | La medida es 64,35 dB y el límite, 60 dB. | ¿Ha fallado la muestra, el método o el diseño? | Software | 2025-06-11 | Se cambia el requisito | Compras | 2025-07-29 |
| H-20 | R-27 | R-27 no dice en qué condiciones se mide | Hueco | Corregir | diseño, 8.1 | No consta la temperatura del laboratorio ni la tensión de alimentación. | ¿En qué condiciones se da por bueno? | Compras | 2026-02-12 | Se cambia el diseño | Calidad | 2026-04-11 |
| H-21 | R-28 | «Tornillo M3 × 8» depende de un solo proveedor | Duda técnica | Observación | diseño, 8.2 | Solo la sirve Resortes Albariño, en 5 días. | ¿Se busca una segunda fuente? | Software | 2025-06-09 | Se cambia el requisito | Electrónica | 2025-06-19 |
| H-22 | R-32 | Falta la tolerancia de «Regulador de 12 V» | Hueco | Corregir | diseño, 9.4 | El plano da la medida nominal y deja la tolerancia en blanco. | ¿Qué tolerancia admite el montaje? | Calidad | 2026-08-04 | Se cambia el requisito | Software | 2026-09-17 |
| H-23 | R-35 | Falta la tolerancia de «Arandela dentada M4» | Hueco | Corregir | diseño, 10.1 | El plano da la medida nominal y deja la tolerancia en blanco. | ¿Qué tolerancia admite el montaje? | Diseño mecánico | 2025-12-27 | Se acepta | Compras | 2026-02-11 |

## Puntos abiertos

- Hallazgos abiertos: 3 de 23.
- La columna «Dónde» remite a un documento de diseño que no está en `material`.

## Historial

| Versión | Fecha | Qué cambia | Propuesta |
| ------- | ----- | ---------- | --------- |
| 1       | 2026-12-17 | Primera versión, sacada de la hoja «Hallazgos» en el original |           |
