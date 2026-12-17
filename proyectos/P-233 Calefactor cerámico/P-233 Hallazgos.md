---
tipo: documento
proyecto: "[[P-233 Calefactor cerámico]]"
departamento:
version: 1
original: "[[CLING-cartera-40-productos.xlsx]]"
---

Hallazgos sobre los requisitos de [[P-233 Requisitos]].

## Abiertos

| Hallazgo | Requisito | Frase | Tipo | Gravedad | Dónde | Qué se ve | Pregunta | Lo vio | Abierto |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| H-01 | R-01 | R-01 no dice en qué condiciones se mide | Hueco | Corregir | diseño, 4.3 | No consta la temperatura del laboratorio ni la tensión de alimentación. | ¿En qué condiciones se da por bueno? | Calidad | 2025-05-28 |
| H-02 | R-04 | La cantidad de «Microcontrolador de 8 bits» no coincide | Contradicción | Corregir | diseño, 4.5 | La lista de piezas lleva 1 y el diseño habla de 3. | ¿Se corrige la lista o el diseño? | Diseño mecánico | 2025-10-12 |
| H-03 | R-05 | «Placa de control» depende de un solo proveedor | Duda técnica | Observación | diseño, 4.5 | Solo la sirve Circuitos Valdemora, en 60 días. | ¿Se busca una segunda fuente? | Compras | 2025-09-24 |
| H-04 | R-11 | R-11 no dice en qué condiciones se mide | Hueco | Corregir | diseño, 5.6 | No consta la temperatura del laboratorio ni la tensión de alimentación. | ¿En qué condiciones se da por bueno? | Compras | 2026-04-24 |
| H-05 | R-13 | La cantidad de «Mazo de cables interno» no coincide | Contradicción | Corregir | diseño, 6.1 | La lista de piezas lleva 1 y el diseño habla de 3. | ¿Se corrige la lista o el diseño? | Software | 2026-06-18 |
| H-09 | R-25 | Falta la tolerancia de «Varistor» | Hueco | Corregir | diseño, 7.4 | El plano da la medida nominal y deja la tolerancia en blanco. | ¿Qué tolerancia admite el montaje? | Calidad | 2026-07-30 |

## Cerrados

| Hallazgo | Requisito | Frase | Tipo | Gravedad | Dónde | Qué se ve | Pregunta | Lo vio | Abierto | Decisión | Decide | Cerrado |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| H-06 | R-14 | No se sabe cómo envejece lo que pide R-14 | Duda técnica | Corregir | diseño, 6.3 | Todas las medidas son de muestras nuevas. | ¿Hace falta medirlo después del ensayo de vida? | Electrónica | 2025-08-12 | Se cambia el diseño | Software | 2025-09-16 |
| H-07 | R-16 | R-16 no dice en qué condiciones se mide | Hueco | Corregir | diseño, 6.1 | No consta la temperatura del laboratorio ni la tensión de alimentación. | ¿En qué condiciones se da por bueno? | Software | 2026-09-17 | Se cambia el requisito | Electrónica | 2026-11-24 |
| H-08 | R-22 | La cantidad de «Diodo rectificador» no coincide | Contradicción | Corregir | diseño, 7.2 | La lista de piezas lleva 4 y el diseño habla de 6. | ¿Se corrige la lista o el diseño? | Electrónica | 2025-09-03 | Se cambia el diseño | Software | 2025-09-27 |
| H-10 | R-25 | No se sabe cómo envejece lo que pide R-25 | Duda técnica | Corregir | diseño, 7.4 | Todas las medidas son de muestras nuevas. | ¿Hace falta medirlo después del ensayo de vida? | Compras | 2025-08-11 | Se cambia el requisito | Software | 2025-10-19 |
| H-11 | R-27 | Falta la tolerancia de «Placa de control» | Hueco | Corregir | diseño, 8.5 | El plano da la medida nominal y deja la tolerancia en blanco. | ¿Qué tolerancia admite el montaje? | Software | 2025-11-08 | Se acepta | Diseño mecánico | 2025-12-20 |
| H-12 | R-32 | R-32 no dice en qué condiciones se mide | Hueco | Corregir | diseño, 9.2 | No consta la temperatura del laboratorio ni la tensión de alimentación. | ¿En qué condiciones se da por bueno? | Calidad | 2025-10-20 | Se cambia el diseño | Diseño mecánico | 2025-12-11 |
| H-13 | R-35 | La cantidad de «Zumbador» no coincide | Contradicción | Corregir | diseño, 10.1 | La lista de piezas lleva 1 y el diseño habla de 2. | ¿Se corrige la lista o el diseño? | Diseño mecánico | 2025-08-24 | Se acepta | Software | 2025-09-19 |

## Puntos abiertos

- Hallazgos abiertos: 6 de 13.
- La columna «Dónde» remite a un documento de diseño que no está en `material`.

## Historial

| Versión | Fecha | Qué cambia | Propuesta |
| ------- | ----- | ---------- | --------- |
| 1       | 2026-12-17 | Primera versión, sacada de la hoja «Hallazgos» en el original |           |
