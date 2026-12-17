---
tipo: documento
proyecto: "[[P-206 Batidora de mano]]"
departamento:
version: 1
original: "[[CLING-cartera-40-productos.xlsx]]"
---

Hallazgos sobre los requisitos de [[P-206 Requisitos]].

## Abiertos

| Hallazgo | Requisito | Frase | Tipo | Gravedad | Dónde | Qué se ve | Pregunta | Lo vio | Abierto |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| H-01 | R-06 | No se sabe cómo envejece lo que pide R-06 | Duda técnica | Corregir | diseño, 4.1 | Todas las medidas son de muestras nuevas. | ¿Hace falta medirlo después del ensayo de vida? | Compras | 2025-04-29 |
| H-03 | R-08 | El precio de «Pie de goma» está sin confirmar | Hueco | Observación | diseño, 4.5 | Los 0,04 € salen de una oferta sin fecha. | ¿Quién pide una oferta nueva? | Diseño mecánico | 2025-09-19 |
| H-04 | R-12 | El precio de «Arandela dentada M4» está sin confirmar | Hueco | Observación | diseño, 5.1 | Los 0,01 € salen de una oferta sin fecha. | ¿Quién pide una oferta nueva? | Compras | 2025-11-17 |
| H-05 | R-16 | «Carcasa inferior» depende de un solo proveedor | Duda técnica | Observación | diseño, 6.2 | Solo la sirve Chapas del Guadalmedina, en 12 días. | ¿Se busca una segunda fuente? | Diseño mecánico | 2026-11-30 |
| H-06 | R-21 | Falta la tolerancia de «Soporte de chapa plegada» | Hueco | Corregir | diseño, 7.4 | El plano da la medida nominal y deja la tolerancia en blanco. | ¿Qué tolerancia admite el montaje? | Calidad | 2025-01-16 |
| H-08 | R-24 | «Etiqueta de características» depende de un solo proveedor | Duda técnica | Observación | diseño, 7.5 | Solo la sirve Imprenta Técnica Alameda, en 60 días. | ¿Se busca una segunda fuente? | Software | 2025-07-10 |
| H-09 | R-27 | Falta la tolerancia de «Condensador electrolítico» | Hueco | Corregir | diseño, 8.4 | El plano da la medida nominal y deja la tolerancia en blanco. | ¿Qué tolerancia admite el montaje? | Calidad | 2025-10-08 |
| H-10 | R-27 | R-27 no dice en qué condiciones se mide | Hueco | Corregir | diseño, 8.4 | No consta la temperatura del laboratorio ni la tensión de alimentación. | ¿En qué condiciones se da por bueno? | Electrónica | 2025-07-01 |
| H-12 | R-30 | Falta la tolerancia de «Diodo rectificador» | Hueco | Corregir | diseño, 9.2 | El plano da la medida nominal y deja la tolerancia en blanco. | ¿Qué tolerancia admite el montaje? | Compras | 2026-09-13 |
| H-13 | R-30 | No se sabe cómo envejece lo que pide R-30 | Duda técnica | Corregir | diseño, 9.2 | Todas las medidas son de muestras nuevas. | ¿Hace falta medirlo después del ensayo de vida? | Electrónica | 2026-05-07 |
| H-15 | R-34 | R-34 no dice en qué condiciones se mide | Hueco | Corregir | diseño, 10.4 | No consta la temperatura del laboratorio ni la tensión de alimentación. | ¿En qué condiciones se da por bueno? | Diseño mecánico | 2025-08-17 |

## Cerrados

| Hallazgo | Requisito | Frase | Tipo | Gravedad | Dónde | Qué se ve | Pregunta | Lo vio | Abierto | Decisión | Decide | Cerrado |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| H-02 | R-06 | El precio de «Condensador electrolítico» está sin confirmar | Hueco | Observación | diseño, 4.1 | Los 0,05 € salen de una oferta sin fecha. | ¿Quién pide una oferta nueva? | Software | 2025-04-02 | Se acepta | Diseño mecánico | 2025-04-24 |
| H-07 | R-23 | La cantidad de «Fusible térmico» no coincide | Contradicción | Corregir | diseño, 7.4 | La lista de piezas lleva 1 y el diseño habla de 3. | ¿Se corrige la lista o el diseño? | Compras | 2025-06-24 | Se cambia el requisito | Software | 2025-09-01 |
| H-11 | R-28 | El precio de «Regulador de 5 V» está sin confirmar | Hueco | Observación | diseño, 8.2 | Los 0,3 € salen de una oferta sin fecha. | ¿Quién pide una oferta nueva? | Electrónica | 2025-10-30 | Se cambia el requisito | Electrónica | 2026-01-04 |
| H-14 | R-33 | La cantidad de «Carcasa superior» no coincide | Contradicción | Corregir | diseño, 10.6 | La lista de piezas lleva 1 y el diseño habla de 2. | ¿Se corrige la lista o el diseño? | Software | 2026-07-11 | Se cambia el requisito | Diseño mecánico | 2026-09-15 |
| H-16 | R-35 | La cantidad de «Placa de control» no coincide | Contradicción | Corregir | diseño, 10.1 | La lista de piezas lleva 1 y el diseño habla de 2. | ¿Se corrige la lista o el diseño? | Calidad | 2025-09-29 | Se cambia el requisito | Electrónica | 2025-10-11 |
| H-17 | R-35 | El plano y R-35 no dicen lo mismo | Contradicción | Corregir | diseño, 10.1 | El requisito pide 10 años y el plano lleva 12,5 años. | ¿Cuál de los dos manda? | Compras | 2026-11-11 | Se acepta | Diseño mecánico | 2026-12-11 |

## Puntos abiertos

- Hallazgos abiertos: 11 de 17.
- La columna «Dónde» remite a un documento de diseño que no está en `material`.

## Historial

| Versión | Fecha | Qué cambia | Propuesta |
| ------- | ----- | ---------- | --------- |
| 1       | 2026-12-17 | Primera versión, sacada de la hoja «Hallazgos» en el original |           |
