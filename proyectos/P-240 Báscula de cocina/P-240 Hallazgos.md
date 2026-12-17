---
tipo: documento
proyecto: "[[P-240 Báscula de cocina]]"
departamento:
version: 1
original: "[[CLING-cartera-40-productos.xlsx]]"
---

Hallazgos sobre los requisitos de [[P-240 Requisitos]].

## Abiertos

| Hallazgo | Requisito | Frase | Tipo | Gravedad | Dónde | Qué se ve | Pregunta | Lo vio | Abierto |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| H-01 | R-03 | El manual redondea el dato de R-03 | Contradicción | Observación | diseño, 4.2 | El manual dice «unos 250 N» y el requisito, 250 N. | ¿Se pone el valor exacto en el manual? | Calidad | 2026-11-04 |
| H-03 | R-08 | R-08 cumple con un margen del 5,9 % | Duda técnica | Corregir | diseño, 4.4 | La medida es 18,83 N y el límite, 20 N. | ¿Basta ese margen con el producto envejecido? | Software | 2026-10-02 |
| H-06 | R-14 | R-14 cumple con un margen del 2 % | Duda técnica | Corregir | diseño, 6.3 | La medida es 0,49 W y el límite, 0,5 W. | ¿Basta ese margen con el producto envejecido? | Diseño mecánico | 2026-06-28 |
| H-12 | R-24 | R-24 no dice en qué condiciones se mide | Hueco | Corregir | diseño, 7.5 | No consta la temperatura del laboratorio ni la tensión de alimentación. | ¿En qué condiciones se da por bueno? | Compras | 2026-07-20 |
| H-13 | R-26 | R-26 cumple con un margen del 3,9 % | Duda técnica | Corregir | diseño, 8.1 | La medida es 19,21 dB y el límite, 20 dB. | ¿Basta ese margen con el producto envejecido? | Diseño mecánico | 2026-09-17 |
| H-14 | R-26 | El plano y R-26 no dicen lo mismo | Contradicción | Corregir | diseño, 8.1 | El requisito pide 20 dB y el plano lleva 22 dB. | ¿Cuál de los dos manda? | Diseño mecánico | 2026-09-13 |
| H-17 | R-32 | R-32 no dice en qué condiciones se mide | Hueco | Corregir | diseño, 9.6 | No consta la temperatura del laboratorio ni la tensión de alimentación. | ¿En qué condiciones se da por bueno? | Diseño mecánico | 2026-07-06 |

## Cerrados

| Hallazgo | Requisito | Frase | Tipo | Gravedad | Dónde | Qué se ve | Pregunta | Lo vio | Abierto | Decisión | Decide | Cerrado |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| H-02 | R-05 | No se sabe cómo envejece lo que pide R-05 | Duda técnica | Corregir | diseño, 4.6 | Todas las medidas son de muestras nuevas. | ¿Hace falta medirlo después del ensayo de vida? | Calidad | 2026-09-12 | Se cambia el requisito | Diseño mecánico | 2026-10-22 |
| H-04 | R-11 | La cantidad de «Zumbador» no coincide | Contradicción | Corregir | diseño, 5.3 | La lista de piezas lleva 1 y el diseño habla de 2. | ¿Se corrige la lista o el diseño? | Compras | 2026-12-01 | Se cambia el requisito | Electrónica | 2026-12-06 |
| H-05 | R-12 | El plano y R-12 no dicen lo mismo | Contradicción | Corregir | diseño, 5.1 | El requisito pide 120 s y el plano lleva 144 s. | ¿Cuál de los dos manda? | Calidad | 2026-11-29 | Se acepta | Diseño mecánico | 2026-12-11 |
| H-07 | R-14 | «Caja de cartón» depende de un solo proveedor | Duda técnica | Observación | diseño, 6.3 | Solo la sirve Imprenta Técnica Alameda, en 60 días. | ¿Se busca una segunda fuente? | Compras | 2026-09-13 | Se cambia el diseño | Electrónica | 2026-10-03 |
| H-08 | R-18 | El precio de «Regulador de 12 V» está sin confirmar | Hueco | Observación | diseño, 6.2 | Los 0,12 € salen de una oferta sin fecha. | ¿Quién pide una oferta nueva? | Electrónica | 2026-12-11 | Se cambia el requisito | Electrónica | 2026-12-11 |
| H-09 | R-21 | Falta la tolerancia de «Varistor» | Hueco | Corregir | diseño, 7.4 | El plano da la medida nominal y deja la tolerancia en blanco. | ¿Qué tolerancia admite el montaje? | Software | 2026-07-14 | Se cambia el requisito | Calidad | 2026-08-26 |
| H-10 | R-21 | La cantidad de «Muelle de retorno» no coincide | Contradicción | Corregir | diseño, 7.4 | La lista de piezas lleva 2 y el diseño habla de 3. | ¿Se corrige la lista o el diseño? | Electrónica | 2026-09-28 | Se cambia el diseño | Software | 2026-12-02 |
| H-11 | R-23 | R-23 no dice en qué condiciones se mide | Hueco | Corregir | diseño, 7.1 | No consta la temperatura del laboratorio ni la tensión de alimentación. | ¿En qué condiciones se da por bueno? | Calidad | 2026-06-27 | Se cambia el diseño | Diseño mecánico | 2026-09-10 |
| H-15 | R-27 | El plano y R-27 no dicen lo mismo | Contradicción | Corregir | diseño, 8.1 | El requisito pide 24 h y el plano lleva 30 h. | ¿Cuál de los dos manda? | Electrónica | 2026-09-10 | Se cambia el requisito | Electrónica | 2026-09-16 |
| H-16 | R-30 | Falta la tolerancia de «Zumbador» | Hueco | Corregir | diseño, 9.5 | El plano da la medida nominal y deja la tolerancia en blanco. | ¿Qué tolerancia admite el montaje? | Software | 2026-11-01 | Se cambia el diseño | Calidad | 2026-12-11 |
| H-18 | R-33 | No se sabe cómo envejece lo que pide R-33 | Duda técnica | Corregir | diseño, 10.5 | Todas las medidas son de muestras nuevas. | ¿Hace falta medirlo después del ensayo de vida? | Calidad | 2026-09-30 | Se cambia el requisito | Diseño mecánico | 2026-10-21 |
| H-19 | R-33 | No se sabe cómo envejece lo que pide R-33 | Duda técnica | Corregir | diseño, 10.5 | Todas las medidas son de muestras nuevas. | ¿Hace falta medirlo después del ensayo de vida? | Compras | 2026-08-14 | Se cambia el requisito | Diseño mecánico | 2026-09-13 |

## Puntos abiertos

- Hallazgos abiertos: 7 de 19.
- La columna «Dónde» remite a un documento de diseño que no está en `material`.

## Historial

| Versión | Fecha | Qué cambia | Propuesta |
| ------- | ----- | ---------- | --------- |
| 1       | 2026-12-17 | Primera versión, sacada de la hoja «Hallazgos» en el original |           |
