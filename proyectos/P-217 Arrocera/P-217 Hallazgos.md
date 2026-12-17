---
tipo: documento
proyecto: "[[P-217 Arrocera]]"
departamento:
version: 1
original: "[[CLING-cartera-40-productos.xlsx]]"
---

Hallazgos sobre los requisitos de [[P-217 Requisitos]].

## Abiertos

| Hallazgo | Requisito | Frase | Tipo | Gravedad | Dónde | Qué se ve | Pregunta | Lo vio | Abierto |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| H-01 | R-01 | No se sabe cómo envejece lo que pide R-01 | Duda técnica | Corregir | diseño, 4.3 | Todas las medidas son de muestras nuevas. | ¿Hace falta medirlo después del ensayo de vida? | Calidad | 2026-10-11 |
| H-17 | R-33 | Falta la tolerancia de «Tornillo M3 × 8» | Hueco | Corregir | diseño, 10.4 | El plano da la medida nominal y deja la tolerancia en blanco. | ¿Qué tolerancia admite el montaje? | Calidad | 2026-11-21 |

## Cerrados

| Hallazgo | Requisito | Frase | Tipo | Gravedad | Dónde | Qué se ve | Pregunta | Lo vio | Abierto | Decisión | Decide | Cerrado |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| H-02 | R-05 | R-05 no dice en qué condiciones se mide | Hueco | Corregir | diseño, 4.3 | No consta la temperatura del laboratorio ni la tensión de alimentación. | ¿En qué condiciones se da por bueno? | Compras | 2026-10-30 | Se cambia el diseño | Compras | 2026-11-18 |
| H-03 | R-05 | «Fusible térmico» depende de un solo proveedor | Duda técnica | Observación | diseño, 4.3 | Solo la sirve Transformadores Peñalara Baja, en 12 días. | ¿Se busca una segunda fuente? | Diseño mecánico | 2026-11-26 | Se acepta | Calidad | 2026-12-11 |
| H-04 | R-08 | R-08 no dice en qué condiciones se mide | Hueco | Corregir | diseño, 4.2 | No consta la temperatura del laboratorio ni la tensión de alimentación. | ¿En qué condiciones se da por bueno? | Calidad | 2026-12-01 | Se acepta | Electrónica | 2026-12-11 |
| H-05 | R-10 | El precio de «Caja de cartón» está sin confirmar | Hueco | Observación | diseño, 5.6 | Los 0,61 € salen de una oferta sin fecha. | ¿Quién pide una oferta nueva? | Electrónica | 2026-11-20 | Se cambia el diseño | Electrónica | 2026-12-11 |
| H-06 | R-10 | El plano y R-10 no dicen lo mismo | Contradicción | Corregir | diseño, 5.6 | El requisito pide 40 °C y el plano lleva 44 °C. | ¿Cuál de los dos manda? | Compras | 2026-10-20 | Se cambia el diseño | Compras | 2026-12-11 |
| H-07 | R-11 | El manual redondea el dato de R-11 | Contradicción | Observación | diseño, 5.6 | El manual dice «unos 75 °C» y el requisito, 75 °C. | ¿Se pone el valor exacto en el manual? | Compras | 2026-11-13 | Se cambia el requisito | Diseño mecánico | 2026-12-11 |
| H-08 | R-13 | «Diodo rectificador» depende de un solo proveedor | Duda técnica | Observación | diseño, 6.5 | Solo la sirve Electrónica Tresmares, en 30 días. | ¿Se busca una segunda fuente? | Diseño mecánico | 2026-11-17 | Se acepta | Calidad | 2026-12-06 |
| H-09 | R-16 | R-16 cumple con un margen del 0 % | Duda técnica | Corregir | diseño, 6.3 | La medida es 0,1 Ω y el límite, 0,1 Ω. | ¿Basta ese margen con el producto envejecido? | Software | 2026-10-30 | Se acepta | Software | 2026-12-11 |
| H-10 | R-18 | R-18 cumple con un margen del 4,3 % | Duda técnica | Corregir | diseño, 6.1 | La medida es 47,83 mV y el límite, 50 mV. | ¿Basta ese margen con el producto envejecido? | Software | 2026-10-25 | Se cambia el requisito | Calidad | 2026-11-27 |
| H-11 | R-19 | Falta la tolerancia de «Varistor» | Hueco | Corregir | diseño, 6.6 | El plano da la medida nominal y deja la tolerancia en blanco. | ¿Qué tolerancia admite el montaje? | Software | 2026-10-20 | Se acepta | Compras | 2026-11-19 |
| H-12 | R-21 | El precio de «Resistencia de 1 %» está sin confirmar | Hueco | Observación | diseño, 7.1 | Los 0,01 € salen de una oferta sin fecha. | ¿Quién pide una oferta nueva? | Diseño mecánico | 2026-10-11 | Se acepta | Diseño mecánico | 2026-10-12 |
| H-13 | R-25 | El plano y R-25 no dicen lo mismo | Contradicción | Corregir | diseño, 7.3 | El requisito pide 80 % y el plano lleva 88 %. | ¿Cuál de los dos manda? | Electrónica | 2026-11-04 | Se acepta | Diseño mecánico | 2026-12-11 |
| H-14 | R-28 | «Condensador electrolítico» depende de un solo proveedor | Duda técnica | Observación | diseño, 8.6 | Solo la sirve Cables Fontalba, en 5 días. | ¿Se busca una segunda fuente? | Diseño mecánico | 2026-11-08 | Se cambia el requisito | Electrónica | 2026-11-22 |
| H-15 | R-29 | El plano y R-29 no dicen lo mismo | Contradicción | Corregir | diseño, 8.3 | El requisito pide 30 min y el plano lleva 36 min. | ¿Cuál de los dos manda? | Diseño mecánico | 2026-11-29 | Se acepta | Software | 2026-12-09 |
| H-16 | R-32 | R-32 no dice en qué condiciones se mide | Hueco | Corregir | diseño, 9.3 | No consta la temperatura del laboratorio ni la tensión de alimentación. | ¿En qué condiciones se da por bueno? | Electrónica | 2026-11-14 | Se acepta | Compras | 2026-12-11 |

## Puntos abiertos

- Hallazgos abiertos: 2 de 17.
- La columna «Dónde» remite a un documento de diseño que no está en `material`.

## Historial

| Versión | Fecha | Qué cambia | Propuesta |
| ------- | ----- | ---------- | --------- |
| 1       | 2026-12-17 | Primera versión, sacada de la hoja «Hallazgos» en el original |           |
