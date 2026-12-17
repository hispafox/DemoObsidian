---
tipo: documento
proyecto: "[[P-215 Microondas de 23 litros]]"
departamento:
version: 1
original: "[[CLING-cartera-40-productos.xlsx]]"
---

Hallazgos sobre los requisitos de [[P-215 Requisitos]].

## Abiertos

| Hallazgo | Requisito | Frase | Tipo | Gravedad | Dónde | Qué se ve | Pregunta | Lo vio | Abierto |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| H-01 | R-01 | No se sabe cómo envejece lo que pide R-01 | Duda técnica | Corregir | diseño, 4.3 | Todas las medidas son de muestras nuevas. | ¿Hace falta medirlo después del ensayo de vida? | Calidad | 2026-07-07 |
| H-08 | R-10 | R-10 no cumple en la muestra M01 | Duda técnica | Bloquea | diseño, 5.1 | La medida es 37,94 °C y el límite, 40 °C. | ¿Ha fallado la muestra, el método o el diseño? | Compras | 2026-04-15 |
| H-22 | R-30 | La cantidad de «Pie de goma» no coincide | Contradicción | Corregir | diseño, 9.6 | La lista de piezas lleva 4 y el diseño habla de 5. | ¿Se corrige la lista o el diseño? | Electrónica | 2025-03-14 |

## Cerrados

| Hallazgo | Requisito | Frase | Tipo | Gravedad | Dónde | Qué se ve | Pregunta | Lo vio | Abierto | Decisión | Decide | Cerrado |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| H-02 | R-01 | El precio de «Muelle de retorno» está sin confirmar | Hueco | Observación | diseño, 4.3 | Los 0,64 € salen de una oferta sin fecha. | ¿Quién pide una oferta nueva? | Compras | 2025-06-09 | Se acepta | Electrónica | 2025-06-25 |
| H-03 | R-02 | Falta la tolerancia de «Diodo rectificador» | Hueco | Corregir | diseño, 4.1 | El plano da la medida nominal y deja la tolerancia en blanco. | ¿Qué tolerancia admite el montaje? | Electrónica | 2025-10-24 | Se cambia el requisito | Electrónica | 2025-11-19 |
| H-04 | R-05 | R-05 no dice en qué condiciones se mide | Hueco | Corregir | diseño, 4.3 | No consta la temperatura del laboratorio ni la tensión de alimentación. | ¿En qué condiciones se da por bueno? | Software | 2025-05-25 | Se cambia el requisito | Electrónica | 2025-06-17 |
| H-05 | R-08 | El plano y R-08 no dicen lo mismo | Contradicción | Corregir | diseño, 4.4 | El requisito pide 20 N y el plano lleva 24 N. | ¿Cuál de los dos manda? | Software | 2026-11-13 | Se cambia el diseño | Electrónica | 2026-11-19 |
| H-06 | R-08 | El precio de «Regulador de 12 V» está sin confirmar | Hueco | Observación | diseño, 4.4 | Los 0,81 € salen de una oferta sin fecha. | ¿Quién pide una oferta nueva? | Electrónica | 2025-12-17 | Se acepta | Electrónica | 2026-02-06 |
| H-07 | R-09 | No se sabe cómo envejece lo que pide R-09 | Duda técnica | Bloquea | diseño, 5.1 | Todas las medidas son de muestras nuevas. | ¿Hace falta medirlo después del ensayo de vida? | Software | 2026-08-20 | Se cambia el diseño | Diseño mecánico | 2026-10-25 |
| H-09 | R-11 | La cantidad de «Condensador electrolítico» no coincide | Contradicción | Corregir | diseño, 5.5 | La lista de piezas lleva 4 y el diseño habla de 5. | ¿Se corrige la lista o el diseño? | Calidad | 2026-08-05 | Se cambia el diseño | Compras | 2026-10-13 |
| H-10 | R-11 | R-11 cumple con un margen del 5,4 % | Duda técnica | Corregir | diseño, 5.5 | La medida es 70,93 °C y el límite, 75 °C. | ¿Basta ese margen con el producto envejecido? | Diseño mecánico | 2025-09-29 | Se cambia el diseño | Diseño mecánico | 2025-12-04 |
| H-11 | R-12 | R-12 cumple con un margen del 5,5 % | Duda técnica | Corregir | diseño, 5.1 | La medida es 113,44 s y el límite, 120 s. | ¿Basta ese margen con el producto envejecido? | Calidad | 2024-11-27 | Se cambia el diseño | Diseño mecánico | 2025-02-05 |
| H-12 | R-14 | No se sabe cómo envejece lo que pide R-14 | Duda técnica | Corregir | diseño, 6.4 | Todas las medidas son de muestras nuevas. | ¿Hace falta medirlo después del ensayo de vida? | Diseño mecánico | 2025-03-23 | Se cambia el requisito | Calidad | 2025-05-24 |
| H-13 | R-15 | R-15 no dice en qué condiciones se mide | Hueco | Corregir | diseño, 6.1 | No consta la temperatura del laboratorio ni la tensión de alimentación. | ¿En qué condiciones se da por bueno? | Electrónica | 2024-12-22 | Se cambia el diseño | Calidad | 2025-01-13 |
| H-14 | R-15 | «Pulsador» depende de un solo proveedor | Duda técnica | Observación | diseño, 6.1 | Solo la sirve Electrónica Tresmares, en 30 días. | ¿Se busca una segunda fuente? | Calidad | 2024-11-21 | Se cambia el requisito | Compras | 2025-01-20 |
| H-15 | R-17 | R-17 cumple con un margen del 1,7 % | Duda técnica | Corregir | diseño, 6.2 | La medida es 4,83 V y el límite, 4,75 V. | ¿Basta ese margen con el producto envejecido? | Electrónica | 2026-05-01 | Se cambia el requisito | Software | 2026-06-25 |
| H-16 | R-19 | R-19 no dice en qué condiciones se mide | Hueco | Corregir | diseño, 6.1 | No consta la temperatura del laboratorio ni la tensión de alimentación. | ¿En qué condiciones se da por bueno? | Electrónica | 2025-12-19 | Se acepta | Calidad | 2026-02-14 |
| H-17 | R-22 | El plano y R-22 no dicen lo mismo | Contradicción | Corregir | diseño, 7.6 | El requisito pide 500 ms y el plano lleva 400 ms. | ¿Cuál de los dos manda? | Diseño mecánico | 2024-09-15 | Se acepta | Electrónica | 2024-09-24 |
| H-18 | R-24 | Falta la tolerancia de «LED indicador» | Hueco | Corregir | diseño, 7.4 | El plano da la medida nominal y deja la tolerancia en blanco. | ¿Qué tolerancia admite el montaje? | Electrónica | 2025-04-30 | Se acepta | Software | 2025-05-07 |
| H-19 | R-24 | El manual redondea el dato de R-24 | Contradicción | Observación | diseño, 7.4 | El manual dice «unos 2 °C» y el requisito, 1,5 °C. | ¿Se pone el valor exacto en el manual? | Electrónica | 2026-06-17 | Se cambia el diseño | Compras | 2026-08-25 |
| H-20 | R-29 | La cantidad de «Casquillo de bronce» no coincide | Contradicción | Corregir | diseño, 8.5 | La lista de piezas lleva 2 y el diseño habla de 3. | ¿Se corrige la lista o el diseño? | Software | 2025-07-02 | Se acepta | Electrónica | 2025-07-22 |
| H-21 | R-30 | No se sabe cómo envejece lo que pide R-30 | Duda técnica | Corregir | diseño, 9.6 | Todas las medidas son de muestras nuevas. | ¿Hace falta medirlo después del ensayo de vida? | Electrónica | 2025-03-05 | Se cambia el diseño | Diseño mecánico | 2025-04-13 |
| H-23 | R-35 | El manual redondea el dato de R-35 | Contradicción | Observación | diseño, 10.3 | El manual dice «unos 10 años» y el requisito, 10 años. | ¿Se pone el valor exacto en el manual? | Compras | 2026-09-10 | Se acepta | Electrónica | 2026-11-21 |

## Puntos abiertos

- Hallazgos abiertos: 3 de 23.
- Abiertos que bloquean: H-08.
- La columna «Dónde» remite a un documento de diseño que no está en `material`.

## Historial

| Versión | Fecha | Qué cambia | Propuesta |
| ------- | ----- | ---------- | --------- |
| 1       | 2026-12-17 | Primera versión, sacada de la hoja «Hallazgos» en el original |           |
