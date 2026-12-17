---
tipo: documento
proyecto: "[[P-218 Yogurtera]]"
departamento:
version: 1
original: "[[CLING-cartera-40-productos.xlsx]]"
---

Hallazgos sobre los requisitos de [[P-218 Requisitos]].

## Abiertos

| Hallazgo | Requisito | Frase | Tipo | Gravedad | Dónde | Qué se ve | Pregunta | Lo vio | Abierto |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| H-01 | R-01 | No se sabe cómo envejece lo que pide R-01 | Duda técnica | Corregir | diseño, 4.1 | Todas las medidas son de muestras nuevas. | ¿Hace falta medirlo después del ensayo de vida? | Diseño mecánico | 2025-08-05 |
| H-06 | R-12 | No se sabe cómo envejece lo que pide R-12 | Duda técnica | Corregir | diseño, 5.3 | Todas las medidas son de muestras nuevas. | ¿Hace falta medirlo después del ensayo de vida? | Electrónica | 2025-08-04 |
| H-07 | R-14 | No se sabe cómo envejece lo que pide R-14 | Duda técnica | Corregir | diseño, 6.1 | Todas las medidas son de muestras nuevas. | ¿Hace falta medirlo después del ensayo de vida? | Electrónica | 2025-05-19 |
| H-09 | R-17 | Falta la tolerancia de «Diodo rectificador» | Hueco | Corregir | diseño, 6.6 | El plano da la medida nominal y deja la tolerancia en blanco. | ¿Qué tolerancia admite el montaje? | Software | 2026-08-18 |
| H-14 | R-23 | No se sabe cómo envejece lo que pide R-23 | Duda técnica | Corregir | diseño, 7.6 | Todas las medidas son de muestras nuevas. | ¿Hace falta medirlo después del ensayo de vida? | Software | 2025-11-25 |
| H-17 | R-27 | R-27 no dice en qué condiciones se mide | Hueco | Corregir | diseño, 8.1 | No consta la temperatura del laboratorio ni la tensión de alimentación. | ¿En qué condiciones se da por bueno? | Compras | 2026-09-18 |
| H-18 | R-30 | Falta la tolerancia de «Mazo de cables interno» | Hueco | Corregir | diseño, 9.2 | El plano da la medida nominal y deja la tolerancia en blanco. | ¿Qué tolerancia admite el montaje? | Software | 2025-10-30 |
| H-20 | R-31 | Falta la tolerancia de «Mazo de cables interno» | Hueco | Corregir | diseño, 9.5 | El plano da la medida nominal y deja la tolerancia en blanco. | ¿Qué tolerancia admite el montaje? | Diseño mecánico | 2026-08-02 |
| H-21 | R-32 | No se sabe cómo envejece lo que pide R-32 | Duda técnica | Corregir | diseño, 9.5 | Todas las medidas son de muestras nuevas. | ¿Hace falta medirlo después del ensayo de vida? | Compras | 2025-09-17 |
| H-24 | R-35 | No se sabe cómo envejece lo que pide R-35 | Duda técnica | Corregir | diseño, 10.6 | Todas las medidas son de muestras nuevas. | ¿Hace falta medirlo después del ensayo de vida? | Diseño mecánico | 2026-12-03 |

## Cerrados

| Hallazgo | Requisito | Frase | Tipo | Gravedad | Dónde | Qué se ve | Pregunta | Lo vio | Abierto | Decisión | Decide | Cerrado |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| H-02 | R-03 | R-03 no dice en qué condiciones se mide | Hueco | Corregir | diseño, 4.2 | No consta la temperatura del laboratorio ni la tensión de alimentación. | ¿En qué condiciones se da por bueno? | Diseño mecánico | 2026-01-26 | Se acepta | Software | 2026-03-20 |
| H-03 | R-06 | «Tornillo M3 × 8» depende de un solo proveedor | Duda técnica | Observación | diseño, 4.1 | Solo la sirve Plásticos Noreste, en 12 días. | ¿Se busca una segunda fuente? | Electrónica | 2025-05-25 | Se cambia el requisito | Diseño mecánico | 2025-08-02 |
| H-04 | R-07 | R-07 no dice en qué condiciones se mide | Hueco | Corregir | diseño, 4.5 | No consta la temperatura del laboratorio ni la tensión de alimentación. | ¿En qué condiciones se da por bueno? | Diseño mecánico | 2026-03-27 | Se cambia el requisito | Electrónica | 2026-05-18 |
| H-05 | R-08 | El manual redondea el dato de R-08 | Contradicción | Observación | diseño, 4.5 | El manual dice «unos 20 N» y el requisito, 20 N. | ¿Se pone el valor exacto en el manual? | Software | 2026-09-25 | Se acepta | Software | 2026-09-26 |
| H-08 | R-16 | Falta la tolerancia de «Soporte de chapa plegada» | Hueco | Corregir | diseño, 6.4 | El plano da la medida nominal y deja la tolerancia en blanco. | ¿Qué tolerancia admite el montaje? | Compras | 2026-02-26 | Se cambia el diseño | Electrónica | 2026-05-08 |
| H-10 | R-17 | El plano y R-17 no dicen lo mismo | Contradicción | Corregir | diseño, 6.6 | El requisito pide 4,75 V y el plano lleva 4,28 V. | ¿Cuál de los dos manda? | Diseño mecánico | 2026-09-17 | Se cambia el diseño | Compras | 2026-11-07 |
| H-11 | R-21 | El plano y R-21 no dicen lo mismo | Contradicción | Corregir | diseño, 7.1 | El requisito pide 150 ms y el plano lleva 120 ms. | ¿Cuál de los dos manda? | Electrónica | 2025-07-17 | Se cambia el diseño | Diseño mecánico | 2025-07-31 |
| H-12 | R-22 | El plano y R-22 no dicen lo mismo | Contradicción | Corregir | diseño, 7.5 | El requisito pide 500 ms y el plano lleva 550 ms. | ¿Cuál de los dos manda? | Software | 2026-07-05 | Se cambia el requisito | Software | 2026-08-26 |
| H-13 | R-22 | El plano y R-22 no dicen lo mismo | Contradicción | Corregir | diseño, 7.5 | El requisito pide 500 ms y el plano lleva 400 ms. | ¿Cuál de los dos manda? | Compras | 2026-11-05 | Se cambia el diseño | Calidad | 2026-11-09 |
| H-15 | R-25 | No se sabe cómo envejece lo que pide R-25 | Duda técnica | Corregir | diseño, 7.5 | Todas las medidas son de muestras nuevas. | ¿Hace falta medirlo después del ensayo de vida? | Software | 2025-05-09 | Se cambia el diseño | Diseño mecánico | 2025-07-04 |
| H-16 | R-26 | No se sabe cómo envejece lo que pide R-26 | Duda técnica | Corregir | diseño, 8.5 | Todas las medidas son de muestras nuevas. | ¿Hace falta medirlo después del ensayo de vida? | Diseño mecánico | 2025-05-03 | Se cambia el requisito | Compras | 2025-05-09 |
| H-19 | R-31 | R-31 no dice en qué condiciones se mide | Hueco | Corregir | diseño, 9.5 | No consta la temperatura del laboratorio ni la tensión de alimentación. | ¿En qué condiciones se da por bueno? | Software | 2026-01-08 | Se acepta | Diseño mecánico | 2026-03-03 |
| H-22 | R-33 | La cantidad de «Soporte de chapa plegada» no coincide | Contradicción | Corregir | diseño, 10.5 | La lista de piezas lleva 2 y el diseño habla de 4. | ¿Se corrige la lista o el diseño? | Electrónica | 2026-10-05 | Se cambia el diseño | Software | 2026-10-12 |
| H-23 | R-33 | R-33 no dice en qué condiciones se mide | Hueco | Corregir | diseño, 10.5 | No consta la temperatura del laboratorio ni la tensión de alimentación. | ¿En qué condiciones se da por bueno? | Diseño mecánico | 2026-11-20 | Se acepta | Electrónica | 2026-12-11 |

## Puntos abiertos

- Hallazgos abiertos: 10 de 24.
- La columna «Dónde» remite a un documento de diseño que no está en `material`.

## Historial

| Versión | Fecha | Qué cambia | Propuesta |
| ------- | ----- | ---------- | --------- |
| 1       | 2026-12-17 | Primera versión, sacada de la hoja «Hallazgos» en el original |           |
