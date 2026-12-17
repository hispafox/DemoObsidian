---
tipo: documento
proyecto: "[[P-239 Cepillo de dientes eléctrico]]"
departamento:
version: 1
original: "[[CLING-cartera-40-productos.xlsx]]"
---

Hallazgos sobre los requisitos de [[P-239 Requisitos]].

## Abiertos

| Hallazgo | Requisito | Frase | Tipo | Gravedad | Dónde | Qué se ve | Pregunta | Lo vio | Abierto |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| H-02 | R-03 | R-03 no dice en qué condiciones se mide | Hueco | Corregir | diseño, 4.1 | No consta la temperatura del laboratorio ni la tensión de alimentación. | ¿En qué condiciones se da por bueno? | Calidad | 2026-09-23 |
| H-04 | R-04 | El manual redondea el dato de R-04 | Contradicción | Observación | diseño, 4.3 | El manual dice «unos 2 mm» y el requisito, 1,5 mm. | ¿Se pone el valor exacto en el manual? | Electrónica | 2026-10-24 |
| H-05 | R-05 | R-05 no dice en qué condiciones se mide | Hueco | Corregir | diseño, 4.6 | No consta la temperatura del laboratorio ni la tensión de alimentación. | ¿En qué condiciones se da por bueno? | Calidad | 2026-11-02 |
| H-07 | R-06 | El plano y R-06 no dicen lo mismo | Contradicción | Corregir | diseño, 4.3 | El requisito pide 1,2 N·m y el plano lleva 1,44 N·m. | ¿Cuál de los dos manda? | Software | 2026-11-29 |
| H-11 | R-12 | «Condensador electrolítico» depende de un solo proveedor | Duda técnica | Observación | diseño, 5.3 | Solo la sirve Electrónica Tresmares, en 30 días. | ¿Se busca una segunda fuente? | Compras | 2026-12-03 |
| H-14 | R-20 | R-20 cumple con un margen del 4 % | Duda técnica | Corregir | diseño, 6.5 | La medida es 86,37 % y el límite, 90 %. | ¿Basta ese margen con el producto envejecido? | Diseño mecánico | 2026-09-21 |
| H-17 | R-23 | «Eje de acero de 6 mm» depende de un solo proveedor | Duda técnica | Observación | diseño, 7.5 | Solo la sirve Fundición Río Seco, en 60 días. | ¿Se busca una segunda fuente? | Diseño mecánico | 2026-10-28 |
| H-18 | R-23 | El manual redondea el dato de R-23 | Contradicción | Observación | diseño, 7.5 | El manual dice «unos 1000 eventos» y el requisito, 1000 eventos. | ¿Se pone el valor exacto en el manual? | Calidad | 2026-11-11 |
| H-22 | R-30 | No se sabe cómo envejece lo que pide R-30 | Duda técnica | Corregir | diseño, 9.5 | Todas las medidas son de muestras nuevas. | ¿Hace falta medirlo después del ensayo de vida? | Calidad | 2026-10-27 |
| H-24 | R-33 | El manual redondea el dato de R-33 | Contradicción | Observación | diseño, 10.6 | El manual dice «unos 5 %» y el requisito, 5 %. | ¿Se pone el valor exacto en el manual? | Software | 2026-10-15 |

## Cerrados

| Hallazgo | Requisito | Frase | Tipo | Gravedad | Dónde | Qué se ve | Pregunta | Lo vio | Abierto | Decisión | Decide | Cerrado |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| H-01 | R-02 | El precio de «Caja de cartón» está sin confirmar | Hueco | Observación | diseño, 4.4 | Los 0,34 € salen de una oferta sin fecha. | ¿Quién pide una oferta nueva? | Compras | 2026-11-26 | Se acepta | Compras | 2026-12-11 |
| H-03 | R-03 | «Pulsador» depende de un solo proveedor | Duda técnica | Observación | diseño, 4.1 | Solo la sirve Componentes Levadía, en 25 días. | ¿Se busca una segunda fuente? | Compras | 2026-09-28 | Se acepta | Software | 2026-11-17 |
| H-06 | R-06 | El plano y R-06 no dicen lo mismo | Contradicción | Corregir | diseño, 4.3 | El requisito pide 1,2 N·m y el plano lleva 1,08 N·m. | ¿Cuál de los dos manda? | Electrónica | 2026-09-25 | Se cambia el diseño | Electrónica | 2026-11-15 |
| H-08 | R-08 | R-08 no dice en qué condiciones se mide | Hueco | Corregir | diseño, 4.4 | No consta la temperatura del laboratorio ni la tensión de alimentación. | ¿En qué condiciones se da por bueno? | Calidad | 2026-12-01 | Se cambia el requisito | Calidad | 2026-12-11 |
| H-09 | R-09 | No se sabe cómo envejece lo que pide R-09 | Duda técnica | Bloquea | diseño, 5.5 | Todas las medidas son de muestras nuevas. | ¿Hace falta medirlo después del ensayo de vida? | Electrónica | 2026-10-19 | Se cambia el requisito | Electrónica | 2026-10-20 |
| H-10 | R-11 | La cantidad de «Zumbador» no coincide | Contradicción | Corregir | diseño, 5.2 | La lista de piezas lleva 1 y el diseño habla de 2. | ¿Se corrige la lista o el diseño? | Compras | 2026-09-18 | Se cambia el diseño | Diseño mecánico | 2026-10-01 |
| H-12 | R-16 | «Tornillo M3 × 8» depende de un solo proveedor | Duda técnica | Observación | diseño, 6.3 | Solo la sirve Plegados Río Tinto Viejo, en 25 días. | ¿Se busca una segunda fuente? | Diseño mecánico | 2026-09-30 | Se acepta | Compras | 2026-10-05 |
| H-13 | R-19 | El plano y R-19 no dicen lo mismo | Contradicción | Corregir | diseño, 6.2 | El requisito pide 20 °C y el plano lleva 22 °C. | ¿Cuál de los dos manda? | Compras | 2026-12-11 | Se cambia el requisito | Software | 2026-12-11 |
| H-15 | R-20 | El plano y R-20 no dicen lo mismo | Contradicción | Corregir | diseño, 6.5 | El requisito pide 90 % y el plano lleva 81 %. | ¿Cuál de los dos manda? | Software | 2026-10-29 | Se cambia el diseño | Electrónica | 2026-11-10 |
| H-16 | R-21 | Falta la tolerancia de «Relé de 12 V» | Hueco | Corregir | diseño, 7.2 | El plano da la medida nominal y deja la tolerancia en blanco. | ¿Qué tolerancia admite el montaje? | Software | 2026-12-01 | Se cambia el requisito | Software | 2026-12-11 |
| H-19 | R-25 | No se sabe cómo envejece lo que pide R-25 | Duda técnica | Corregir | diseño, 7.2 | Todas las medidas son de muestras nuevas. | ¿Hace falta medirlo después del ensayo de vida? | Electrónica | 2026-10-20 | Se cambia el requisito | Software | 2026-12-11 |
| H-20 | R-27 | R-27 no cumple en la muestra M01 | Duda técnica | Bloquea | diseño, 8.2 | La medida es 22,71 h y el límite, 24 h. | ¿Ha fallado la muestra, el método o el diseño? | Compras | 2026-11-14 | Se cambia el requisito | Electrónica | 2026-12-11 |
| H-21 | R-28 | Falta la tolerancia de «Microcontrolador de 8 bits» | Hueco | Corregir | diseño, 8.4 | El plano da la medida nominal y deja la tolerancia en blanco. | ¿Qué tolerancia admite el montaje? | Compras | 2026-09-14 | Se cambia el requisito | Electrónica | 2026-10-23 |
| H-23 | R-32 | R-32 cumple con un margen del 0 % | Duda técnica | Corregir | diseño, 9.2 | La medida es 4 ref. y el límite, 4 ref.. | ¿Basta ese margen con el producto envejecido? | Calidad | 2026-10-25 | Se cambia el requisito | Compras | 2026-12-11 |
| H-25 | R-33 | R-33 no dice en qué condiciones se mide | Hueco | Corregir | diseño, 10.6 | No consta la temperatura del laboratorio ni la tensión de alimentación. | ¿En qué condiciones se da por bueno? | Software | 2026-09-08 | Se cambia el diseño | Compras | 2026-11-13 |

## Puntos abiertos

- Hallazgos abiertos: 10 de 25.
- La columna «Dónde» remite a un documento de diseño que no está en `material`.

## Historial

| Versión | Fecha | Qué cambia | Propuesta |
| ------- | ----- | ---------- | --------- |
| 1       | 2026-12-17 | Primera versión, sacada de la hoja «Hallazgos» en el original |           |
