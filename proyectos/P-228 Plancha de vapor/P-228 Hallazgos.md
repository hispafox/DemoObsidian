---
tipo: documento
proyecto: "[[P-228 Plancha de vapor]]"
departamento:
version: 1
original: "[[CLING-cartera-40-productos.xlsx]]"
---

Hallazgos sobre los requisitos de [[P-228 Requisitos]].

## Abiertos

| Hallazgo | Requisito | Frase | Tipo | Gravedad | Dónde | Qué se ve | Pregunta | Lo vio | Abierto |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| H-02 | R-02 | El precio de «Fusible térmico» está sin confirmar | Hueco | Observación | diseño, 4.5 | Los 0,67 € salen de una oferta sin fecha. | ¿Quién pide una oferta nueva? | Calidad | 2026-09-14 |
| H-07 | R-09 | El manual redondea el dato de R-09 | Contradicción | Observación | diseño, 5.3 | El manual dice «unos 60 °C» y el requisito, 60 °C. | ¿Se pone el valor exacto en el manual? | Calidad | 2026-09-21 |
| H-13 | R-15 | Falta la tolerancia de «Tornillo M3 × 8» | Hueco | Corregir | diseño, 6.6 | El plano da la medida nominal y deja la tolerancia en blanco. | ¿Qué tolerancia admite el montaje? | Software | 2026-10-20 |
| H-19 | R-21 | R-21 no dice en qué condiciones se mide | Hueco | Corregir | diseño, 7.2 | No consta la temperatura del laboratorio ni la tensión de alimentación. | ¿En qué condiciones se da por bueno? | Software | 2026-09-20 |
| H-27 | R-29 | El manual redondea el dato de R-29 | Contradicción | Observación | diseño, 8.2 | El manual dice «unos 30 min» y el requisito, 30 min. | ¿Se pone el valor exacto en el manual? | Electrónica | 2026-09-16 |

## Cerrados

| Hallazgo | Requisito | Frase | Tipo | Gravedad | Dónde | Qué se ve | Pregunta | Lo vio | Abierto | Decisión | Decide | Cerrado |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| H-01 | R-01 | La cantidad de «Caja de cartón» no coincide | Contradicción | Corregir | diseño, 4.3 | La lista de piezas lleva 1 y el diseño habla de 3. | ¿Se corrige la lista o el diseño? | Diseño mecánico | 2026-10-14 | Se cambia el diseño | Diseño mecánico | 2026-11-28 |
| H-03 | R-04 | La cantidad de «Regulador de 5 V» no coincide | Contradicción | Corregir | diseño, 4.3 | La lista de piezas lleva 1 y el diseño habla de 3. | ¿Se corrige la lista o el diseño? | Diseño mecánico | 2026-10-29 | Se cambia el requisito | Electrónica | 2026-11-09 |
| H-04 | R-05 | Falta la tolerancia de «Pie de goma» | Hueco | Corregir | diseño, 4.3 | El plano da la medida nominal y deja la tolerancia en blanco. | ¿Qué tolerancia admite el montaje? | Software | 2026-09-14 | Se cambia el diseño | Electrónica | 2026-10-10 |
| H-05 | R-07 | El plano y R-07 no dicen lo mismo | Contradicción | Corregir | diseño, 4.5 | El requisito pide 10000 ciclos y el plano lleva 12000 ciclos. | ¿Cuál de los dos manda? | Calidad | 2026-12-09 | Se cambia el requisito | Calidad | 2026-12-11 |
| H-06 | R-07 | El plano y R-07 no dicen lo mismo | Contradicción | Corregir | diseño, 4.5 | El requisito pide 10000 ciclos y el plano lleva 12500 ciclos. | ¿Cuál de los dos manda? | Software | 2026-09-22 | Se cambia el requisito | Compras | 2026-10-31 |
| H-08 | R-10 | La cantidad de «Muelle de retorno» no coincide | Contradicción | Corregir | diseño, 5.2 | La lista de piezas lleva 2 y el diseño habla de 4. | ¿Se corrige la lista o el diseño? | Calidad | 2026-09-29 | Se cambia el diseño | Compras | 2026-12-11 |
| H-09 | R-13 | Falta la tolerancia de «Carcasa superior» | Hueco | Corregir | diseño, 6.1 | El plano da la medida nominal y deja la tolerancia en blanco. | ¿Qué tolerancia admite el montaje? | Electrónica | 2026-10-08 | Se acepta | Electrónica | 2026-11-22 |
| H-10 | R-13 | Falta la tolerancia de «Muelle de retorno» | Hueco | Corregir | diseño, 6.1 | El plano da la medida nominal y deja la tolerancia en blanco. | ¿Qué tolerancia admite el montaje? | Diseño mecánico | 2026-11-24 | Se cambia el requisito | Software | 2026-12-11 |
| H-11 | R-14 | La cantidad de «Pulsador» no coincide | Contradicción | Corregir | diseño, 6.5 | La lista de piezas lleva 3 y el diseño habla de 4. | ¿Se corrige la lista o el diseño? | Software | 2026-11-23 | Se cambia el requisito | Compras | 2026-12-11 |
| H-12 | R-15 | R-15 no dice en qué condiciones se mide | Hueco | Corregir | diseño, 6.6 | No consta la temperatura del laboratorio ni la tensión de alimentación. | ¿En qué condiciones se da por bueno? | Diseño mecánico | 2026-10-26 | Se acepta | Electrónica | 2026-11-29 |
| H-14 | R-18 | La cantidad de «Carcasa superior» no coincide | Contradicción | Corregir | diseño, 6.3 | La lista de piezas lleva 1 y el diseño habla de 3. | ¿Se corrige la lista o el diseño? | Electrónica | 2026-10-29 | Se acepta | Compras | 2026-12-11 |
| H-15 | R-18 | No se sabe cómo envejece lo que pide R-18 | Duda técnica | Corregir | diseño, 6.3 | Todas las medidas son de muestras nuevas. | ¿Hace falta medirlo después del ensayo de vida? | Electrónica | 2026-11-13 | Se cambia el requisito | Calidad | 2026-12-04 |
| H-16 | R-19 | El plano y R-19 no dicen lo mismo | Contradicción | Corregir | diseño, 6.6 | El requisito pide 20 °C y el plano lleva 24 °C. | ¿Cuál de los dos manda? | Compras | 2026-11-29 | Se acepta | Software | 2026-12-11 |
| H-17 | R-20 | Falta la tolerancia de «Cable de red con clavija» | Hueco | Corregir | diseño, 6.1 | El plano da la medida nominal y deja la tolerancia en blanco. | ¿Qué tolerancia admite el montaje? | Software | 2026-11-22 | Se cambia el diseño | Software | 2026-12-11 |
| H-18 | R-20 | La cantidad de «Conector de cuatro vías» no coincide | Contradicción | Corregir | diseño, 6.1 | La lista de piezas lleva 3 y el diseño habla de 4. | ¿Se corrige la lista o el diseño? | Software | 2026-10-11 | Se cambia el requisito | Software | 2026-11-26 |
| H-20 | R-22 | «Regulador de 5 V» depende de un solo proveedor | Duda técnica | Observación | diseño, 7.5 | Solo la sirve Componentes Levadía, en 25 días. | ¿Se busca una segunda fuente? | Calidad | 2026-09-27 | Se cambia el diseño | Calidad | 2026-11-18 |
| H-21 | R-22 | El precio de «Resistencia de 1 %» está sin confirmar | Hueco | Observación | diseño, 7.5 | Los 0,01 € salen de una oferta sin fecha. | ¿Quién pide una oferta nueva? | Electrónica | 2026-11-21 | Se cambia el requisito | Diseño mecánico | 2026-11-23 |
| H-22 | R-24 | No se sabe cómo envejece lo que pide R-24 | Duda técnica | Corregir | diseño, 7.4 | Todas las medidas son de muestras nuevas. | ¿Hace falta medirlo después del ensayo de vida? | Software | 2026-09-08 | Se cambia el diseño | Diseño mecánico | 2026-10-13 |
| H-23 | R-25 | No se sabe cómo envejece lo que pide R-25 | Duda técnica | Corregir | diseño, 7.1 | Todas las medidas son de muestras nuevas. | ¿Hace falta medirlo después del ensayo de vida? | Electrónica | 2026-12-04 | Se acepta | Diseño mecánico | 2026-12-11 |
| H-24 | R-26 | El plano y R-26 no dicen lo mismo | Contradicción | Corregir | diseño, 8.3 | El requisito pide 58 dB y el plano lleva 46,4 dB. | ¿Cuál de los dos manda? | Calidad | 2026-10-28 | Se cambia el diseño | Compras | 2026-12-11 |
| H-25 | R-27 | La cantidad de «Conector de cuatro vías» no coincide | Contradicción | Corregir | diseño, 8.4 | La lista de piezas lleva 3 y el diseño habla de 4. | ¿Se corrige la lista o el diseño? | Electrónica | 2026-11-04 | Se acepta | Software | 2026-11-27 |
| H-26 | R-28 | R-28 no dice en qué condiciones se mide | Hueco | Corregir | diseño, 8.5 | No consta la temperatura del laboratorio ni la tensión de alimentación. | ¿En qué condiciones se da por bueno? | Software | 2026-12-04 | Se cambia el requisito | Calidad | 2026-12-11 |
| H-28 | R-30 | El precio de «Diodo rectificador» está sin confirmar | Hueco | Observación | diseño, 9.1 | Los 0,03 € salen de una oferta sin fecha. | ¿Quién pide una oferta nueva? | Diseño mecánico | 2026-11-17 | Se cambia el diseño | Diseño mecánico | 2026-12-11 |
| H-29 | R-31 | Falta la tolerancia de «Regulador de 12 V» | Hueco | Corregir | diseño, 9.6 | El plano da la medida nominal y deja la tolerancia en blanco. | ¿Qué tolerancia admite el montaje? | Software | 2026-11-19 | Se cambia el requisito | Compras | 2026-12-11 |
| H-30 | R-34 | No se sabe cómo envejece lo que pide R-34 | Duda técnica | Corregir | diseño, 10.5 | Todas las medidas son de muestras nuevas. | ¿Hace falta medirlo después del ensayo de vida? | Electrónica | 2026-11-17 | Se cambia el diseño | Diseño mecánico | 2026-12-11 |

## Puntos abiertos

- Hallazgos abiertos: 5 de 30.
- La columna «Dónde» remite a un documento de diseño que no está en `material`.

## Historial

| Versión | Fecha | Qué cambia | Propuesta |
| ------- | ----- | ---------- | --------- |
| 1       | 2026-12-17 | Primera versión, sacada de la hoja «Hallazgos» en el original |           |
