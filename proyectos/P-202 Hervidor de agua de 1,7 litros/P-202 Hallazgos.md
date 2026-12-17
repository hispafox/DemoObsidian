---
tipo: documento
proyecto: "[[P-202 Hervidor de agua de 1,7 litros]]"
departamento:
version: 1
original: "[[CLING-cartera-40-productos.xlsx]]"
---

Hallazgos sobre los requisitos de [[P-202 Requisitos]].

## Abiertos

| Hallazgo | Requisito | Frase | Tipo | Gravedad | Dónde | Qué se ve | Pregunta | Lo vio | Abierto |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| H-01 | R-01 | No se sabe cómo envejece lo que pide R-01 | Duda técnica | Corregir | diseño, 4.1 | Todas las medidas son de muestras nuevas. | ¿Hace falta medirlo después del ensayo de vida? | Electrónica | 2024-12-11 |
| H-09 | R-09 | El manual redondea el dato de R-09 | Contradicción | Observación | diseño, 5.6 | El manual dice «unos 60 °C» y el requisito, 60 °C. | ¿Se pone el valor exacto en el manual? | Calidad | 2025-04-13 |
| H-12 | R-18 | No se sabe cómo envejece lo que pide R-18 | Duda técnica | Corregir | diseño, 6.5 | Todas las medidas son de muestras nuevas. | ¿Hace falta medirlo después del ensayo de vida? | Electrónica | 2025-12-02 |
| H-13 | R-18 | El plano y R-18 no dicen lo mismo | Contradicción | Corregir | diseño, 6.5 | El requisito pide 50 mV y el plano lleva 62,5 mV. | ¿Cuál de los dos manda? | Calidad | 2025-06-03 |
| H-15 | R-20 | R-20 no dice en qué condiciones se mide | Hueco | Corregir | diseño, 6.1 | No consta la temperatura del laboratorio ni la tensión de alimentación. | ¿En qué condiciones se da por bueno? | Calidad | 2026-03-20 |
| H-18 | R-25 | La cantidad de «Muelle de retorno» no coincide | Contradicción | Corregir | diseño, 7.5 | La lista de piezas lleva 2 y el diseño habla de 4. | ¿Se corrige la lista o el diseño? | Software | 2026-05-06 |
| H-19 | R-26 | El manual redondea el dato de R-26 | Contradicción | Observación | diseño, 8.2 | El manual dice «unos 68 dB» y el requisito, 68 dB. | ¿Se pone el valor exacto en el manual? | Compras | 2025-08-21 |
| H-22 | R-30 | R-30 no dice en qué condiciones se mide | Hueco | Corregir | diseño, 9.1 | No consta la temperatura del laboratorio ni la tensión de alimentación. | ¿En qué condiciones se da por bueno? | Diseño mecánico | 2025-10-23 |
| H-25 | R-34 | El plano y R-34 no dicen lo mismo | Contradicción | Corregir | diseño, 10.3 | El requisito pide 50 pasadas y el plano lleva 40 pasadas. | ¿Cuál de los dos manda? | Compras | 2025-01-12 |

## Cerrados

| Hallazgo | Requisito | Frase | Tipo | Gravedad | Dónde | Qué se ve | Pregunta | Lo vio | Abierto | Decisión | Decide | Cerrado |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| H-02 | R-02 | R-02 cumple con un margen del 3,5 % | Duda técnica | Corregir | diseño, 4.6 | La medida es 828,18 mm y el límite, 800 mm. | ¿Basta ese margen con el producto envejecido? | Compras | 2025-03-10 | Se acepta | Diseño mecánico | 2025-04-16 |
| H-03 | R-06 | «Zumbador» depende de un solo proveedor | Duda técnica | Observación | diseño, 4.1 | Solo la sirve Sensores Altozano, en 45 días. | ¿Se busca una segunda fuente? | Diseño mecánico | 2026-08-30 | Se cambia el diseño | Software | 2026-10-12 |
| H-04 | R-06 | No se sabe cómo envejece lo que pide R-06 | Duda técnica | Corregir | diseño, 4.1 | Todas las medidas son de muestras nuevas. | ¿Hace falta medirlo después del ensayo de vida? | Calidad | 2025-03-17 | Se cambia el diseño | Software | 2025-03-23 |
| H-05 | R-07 | La cantidad de «Diodo rectificador» no coincide | Contradicción | Corregir | diseño, 4.2 | La lista de piezas lleva 4 y el diseño habla de 5. | ¿Se corrige la lista o el diseño? | Calidad | 2025-11-05 | Se cambia el requisito | Calidad | 2025-11-29 |
| H-06 | R-07 | «Soporte de chapa plegada» depende de un solo proveedor | Duda técnica | Observación | diseño, 4.2 | Solo la sirve Troqueles Sierra Parda, en 30 días. | ¿Se busca una segunda fuente? | Electrónica | 2025-10-08 | Se cambia el requisito | Compras | 2025-11-14 |
| H-07 | R-08 | El precio de «Microcontrolador de 8 bits» está sin confirmar | Hueco | Observación | diseño, 4.2 | Los 0,35 € salen de una oferta sin fecha. | ¿Quién pide una oferta nueva? | Electrónica | 2026-12-07 | Se cambia el diseño | Software | 2026-12-11 |
| H-08 | R-09 | El precio de «Fusible térmico» está sin confirmar | Hueco | Observación | diseño, 5.6 | Los 0,36 € salen de una oferta sin fecha. | ¿Quién pide una oferta nueva? | Calidad | 2025-07-08 | Se cambia el requisito | Calidad | 2025-07-15 |
| H-10 | R-13 | Falta la tolerancia de «Soporte de chapa plegada» | Hueco | Corregir | diseño, 6.4 | El plano da la medida nominal y deja la tolerancia en blanco. | ¿Qué tolerancia admite el montaje? | Calidad | 2025-07-19 | Se cambia el requisito | Diseño mecánico | 2025-09-18 |
| H-11 | R-15 | El precio de «Carcasa superior» está sin confirmar | Hueco | Observación | diseño, 6.1 | Los 0,82 € salen de una oferta sin fecha. | ¿Quién pide una oferta nueva? | Compras | 2025-04-29 | Se acepta | Software | 2025-06-18 |
| H-14 | R-19 | Falta la tolerancia de «Fusible térmico» | Hueco | Corregir | diseño, 6.6 | El plano da la medida nominal y deja la tolerancia en blanco. | ¿Qué tolerancia admite el montaje? | Electrónica | 2025-11-11 | Se cambia el requisito | Electrónica | 2026-01-11 |
| H-16 | R-21 | «Placa de control» depende de un solo proveedor | Duda técnica | Observación | diseño, 7.4 | Solo la sirve Componentes Levadía, en 25 días. | ¿Se busca una segunda fuente? | Electrónica | 2025-09-09 | Se acepta | Diseño mecánico | 2025-09-24 |
| H-17 | R-23 | Falta la tolerancia de «Pie de goma» | Hueco | Corregir | diseño, 7.2 | El plano da la medida nominal y deja la tolerancia en blanco. | ¿Qué tolerancia admite el montaje? | Compras | 2025-11-19 | Se cambia el requisito | Software | 2025-12-14 |
| H-20 | R-29 | El manual redondea el dato de R-29 | Contradicción | Observación | diseño, 8.1 | El manual dice «unos 30 min» y el requisito, 30 min. | ¿Se pone el valor exacto en el manual? | Calidad | 2025-06-25 | Se cambia el diseño | Diseño mecánico | 2025-07-11 |
| H-21 | R-29 | El precio de «Carcasa superior» está sin confirmar | Hueco | Observación | diseño, 8.1 | Los 0,82 € salen de una oferta sin fecha. | ¿Quién pide una oferta nueva? | Software | 2024-12-12 | Se acepta | Software | 2025-01-07 |
| H-23 | R-31 | El precio de «Regulador de 5 V» está sin confirmar | Hueco | Observación | diseño, 9.4 | Los 0,21 € salen de una oferta sin fecha. | ¿Quién pide una oferta nueva? | Compras | 2025-12-30 | Se cambia el diseño | Compras | 2026-02-15 |
| H-24 | R-31 | «Junta tórica» depende de un solo proveedor | Duda técnica | Observación | diseño, 9.4 | Solo la sirve Inyección Costa Brava Sur, en 12 días. | ¿Se busca una segunda fuente? | Electrónica | 2025-01-20 | Se cambia el requisito | Calidad | 2025-01-30 |
| H-26 | R-34 | El precio de «Etiqueta de características» está sin confirmar | Hueco | Observación | diseño, 10.3 | Los 0,03 € salen de una oferta sin fecha. | ¿Quién pide una oferta nueva? | Compras | 2025-02-08 | Se cambia el diseño | Diseño mecánico | 2025-02-15 |

## Puntos abiertos

- Hallazgos abiertos: 9 de 26.
- La columna «Dónde» remite a un documento de diseño que no está en `material`.

## Historial

| Versión | Fecha | Qué cambia | Propuesta |
| ------- | ----- | ---------- | --------- |
| 1       | 2026-12-17 | Primera versión, sacada de la hoja «Hallazgos» en el original |           |
