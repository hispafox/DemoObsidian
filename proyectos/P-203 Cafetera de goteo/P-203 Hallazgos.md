---
tipo: documento
proyecto: "[[P-203 Cafetera de goteo]]"
departamento:
version: 1
original: "[[CLING-cartera-40-productos.xlsx]]"
---

Hallazgos sobre los requisitos de [[P-203 Requisitos]].

## Abiertos

| Hallazgo | Requisito | Frase | Tipo | Gravedad | Dónde | Qué se ve | Pregunta | Lo vio | Abierto |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| H-03 | R-03 | La cantidad de «Casquillo de bronce» no coincide | Contradicción | Corregir | diseño, 4.1 | La lista de piezas lleva 2 y el diseño habla de 3. | ¿Se corrige la lista o el diseño? | Software | 2026-10-08 |
| H-09 | R-15 | El plano y R-15 no dicen lo mismo | Contradicción | Corregir | diseño, 6.6 | El requisito pide 7 MΩ y el plano lleva 6,3 MΩ. | ¿Cuál de los dos manda? | Calidad | 2025-08-14 |
| H-20 | R-32 | El manual redondea el dato de R-32 | Contradicción | Observación | diseño, 9.1 | El manual dice «unos 4 ref.» y el requisito, 4 ref.. | ¿Se pone el valor exacto en el manual? | Compras | 2025-05-21 |

## Cerrados

| Hallazgo | Requisito | Frase | Tipo | Gravedad | Dónde | Qué se ve | Pregunta | Lo vio | Abierto | Decisión | Decide | Cerrado |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| H-01 | R-01 | El precio de «Sensor de temperatura» está sin confirmar | Hueco | Observación | diseño, 4.1 | Los 0,6 € salen de una oferta sin fecha. | ¿Quién pide una oferta nueva? | Electrónica | 2026-09-30 | Se acepta | Software | 2026-12-11 |
| H-02 | R-02 | El plano y R-02 no dicen lo mismo | Contradicción | Corregir | diseño, 4.3 | El requisito pide 800 mm y el plano lleva 1000 mm. | ¿Cuál de los dos manda? | Software | 2026-06-22 | Se cambia el diseño | Software | 2026-07-24 |
| H-04 | R-03 | El manual redondea el dato de R-03 | Contradicción | Observación | diseño, 4.1 | El manual dice «unos 250 N» y el requisito, 250 N. | ¿Se pone el valor exacto en el manual? | Compras | 2026-03-07 | Se cambia el diseño | Electrónica | 2026-04-07 |
| H-05 | R-05 | «Zumbador» depende de un solo proveedor | Duda técnica | Observación | diseño, 4.3 | Solo la sirve Cableados Entrerríos, en 15 días. | ¿Se busca una segunda fuente? | Software | 2026-03-22 | Se cambia el diseño | Compras | 2026-05-23 |
| H-06 | R-09 | R-09 no dice en qué condiciones se mide | Hueco | Corregir | diseño, 5.4 | No consta la temperatura del laboratorio ni la tensión de alimentación. | ¿En qué condiciones se da por bueno? | Software | 2026-08-06 | Se cambia el diseño | Compras | 2026-09-11 |
| H-07 | R-10 | El precio de «Diodo rectificador» está sin confirmar | Hueco | Observación | diseño, 5.2 | Los 0,02 € salen de una oferta sin fecha. | ¿Quién pide una oferta nueva? | Compras | 2025-10-26 | Se acepta | Software | 2025-12-02 |
| H-08 | R-14 | Falta la tolerancia de «Pulsador» | Hueco | Corregir | diseño, 6.4 | El plano da la medida nominal y deja la tolerancia en blanco. | ¿Qué tolerancia admite el montaje? | Calidad | 2026-07-27 | Se cambia el diseño | Compras | 2026-07-31 |
| H-10 | R-16 | R-16 no dice en qué condiciones se mide | Hueco | Corregir | diseño, 6.2 | No consta la temperatura del laboratorio ni la tensión de alimentación. | ¿En qué condiciones se da por bueno? | Calidad | 2026-07-26 | Se cambia el requisito | Calidad | 2026-10-02 |
| H-11 | R-19 | El manual redondea el dato de R-19 | Contradicción | Observación | diseño, 6.2 | El manual dice «unos 20 °C» y el requisito, 20 °C. | ¿Se pone el valor exacto en el manual? | Compras | 2025-07-06 | Se cambia el requisito | Electrónica | 2025-07-08 |
| H-12 | R-20 | El precio de «Placa de control» está sin confirmar | Hueco | Observación | diseño, 6.5 | Los 2,59 € salen de una oferta sin fecha. | ¿Quién pide una oferta nueva? | Compras | 2025-09-06 | Se cambia el requisito | Electrónica | 2025-10-16 |
| H-13 | R-23 | R-23 cumple con un margen del 3,3 % | Duda técnica | Corregir | diseño, 7.5 | La medida es 1033 eventos y el límite, 1000 eventos. | ¿Basta ese margen con el producto envejecido? | Diseño mecánico | 2025-12-13 | Se acepta | Compras | 2025-12-19 |
| H-14 | R-23 | La cantidad de «Regulador de 5 V» no coincide | Contradicción | Corregir | diseño, 7.5 | La lista de piezas lleva 1 y el diseño habla de 3. | ¿Se corrige la lista o el diseño? | Software | 2026-10-23 | Se cambia el diseño | Software | 2026-12-11 |
| H-15 | R-24 | No se sabe cómo envejece lo que pide R-24 | Duda técnica | Corregir | diseño, 7.5 | Todas las medidas son de muestras nuevas. | ¿Hace falta medirlo después del ensayo de vida? | Electrónica | 2026-02-22 | Se cambia el requisito | Electrónica | 2026-05-05 |
| H-16 | R-25 | El manual redondea el dato de R-25 | Contradicción | Observación | diseño, 7.1 | El manual dice «unos 80 %» y el requisito, 80 %. | ¿Se pone el valor exacto en el manual? | Electrónica | 2026-02-16 | Se cambia el diseño | Diseño mecánico | 2026-04-23 |
| H-17 | R-27 | La cantidad de «Conector de cuatro vías» no coincide | Contradicción | Corregir | diseño, 8.5 | La lista de piezas lleva 3 y el diseño habla de 5. | ¿Se corrige la lista o el diseño? | Compras | 2026-07-04 | Se cambia el diseño | Diseño mecánico | 2026-08-15 |
| H-18 | R-29 | La cantidad de «Tornillo M3 × 8» no coincide | Contradicción | Corregir | diseño, 8.3 | La lista de piezas lleva 12 y el diseño habla de 14. | ¿Se corrige la lista o el diseño? | Diseño mecánico | 2026-03-07 | Se acepta | Compras | 2026-03-30 |
| H-19 | R-29 | R-29 no dice en qué condiciones se mide | Hueco | Corregir | diseño, 8.3 | No consta la temperatura del laboratorio ni la tensión de alimentación. | ¿En qué condiciones se da por bueno? | Diseño mecánico | 2026-04-29 | Se acepta | Diseño mecánico | 2026-06-26 |
| H-21 | R-33 | Falta la tolerancia de «Tornillo M4 × 12» | Hueco | Corregir | diseño, 10.3 | El plano da la medida nominal y deja la tolerancia en blanco. | ¿Qué tolerancia admite el montaje? | Compras | 2025-10-31 | Se cambia el diseño | Software | 2025-12-07 |
| H-22 | R-33 | El manual redondea el dato de R-33 | Contradicción | Observación | diseño, 10.3 | El manual dice «unos 5 %» y el requisito, 5 %. | ¿Se pone el valor exacto en el manual? | Software | 2026-01-21 | Se cambia el diseño | Diseño mecánico | 2026-04-02 |
| H-23 | R-35 | El plano y R-35 no dicen lo mismo | Contradicción | Corregir | diseño, 10.4 | El requisito pide 10 años y el plano lleva 12 años. | ¿Cuál de los dos manda? | Calidad | 2025-11-18 | Se acepta | Calidad | 2025-11-28 |

## Puntos abiertos

- Hallazgos abiertos: 3 de 23.
- La columna «Dónde» remite a un documento de diseño que no está en `material`.

## Historial

| Versión | Fecha | Qué cambia | Propuesta |
| ------- | ----- | ---------- | --------- |
| 1       | 2026-12-17 | Primera versión, sacada de la hoja «Hallazgos» en el original |           |
