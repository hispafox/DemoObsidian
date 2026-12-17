---
tipo: documento
proyecto: "[[P-227 Fregona a vapor]]"
departamento:
version: 1
original: "[[CLING-cartera-40-productos.xlsx]]"
---

Hallazgos sobre los requisitos de [[P-227 Requisitos]].

## Abiertos

| Hallazgo | Requisito | Frase | Tipo | Gravedad | Dónde | Qué se ve | Pregunta | Lo vio | Abierto |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| H-02 | R-03 | «Fusible térmico» depende de un solo proveedor | Duda técnica | Observación | diseño, 4.2 | Solo la sirve Baterías Altamar, en 12 días. | ¿Se busca una segunda fuente? | Diseño mecánico | 2025-10-06 |
| H-12 | R-23 | Falta la tolerancia de «Carcasa superior» | Hueco | Corregir | diseño, 7.1 | El plano da la medida nominal y deja la tolerancia en blanco. | ¿Qué tolerancia admite el montaje? | Compras | 2025-10-11 |
| H-16 | R-30 | La cantidad de «Mazo de cables interno» no coincide | Contradicción | Corregir | diseño, 9.2 | La lista de piezas lleva 1 y el diseño habla de 3. | ¿Se corrige la lista o el diseño? | Electrónica | 2025-08-10 |

## Cerrados

| Hallazgo | Requisito | Frase | Tipo | Gravedad | Dónde | Qué se ve | Pregunta | Lo vio | Abierto | Decisión | Decide | Cerrado |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| H-01 | R-01 | El precio de «Tornillo M3 × 8» está sin confirmar | Hueco | Observación | diseño, 4.1 | Los 0,05 € salen de una oferta sin fecha. | ¿Quién pide una oferta nueva? | Electrónica | 2026-08-06 | Se cambia el requisito | Diseño mecánico | 2026-10-12 |
| H-03 | R-06 | R-06 no dice en qué condiciones se mide | Hueco | Corregir | diseño, 4.4 | No consta la temperatura del laboratorio ni la tensión de alimentación. | ¿En qué condiciones se da por bueno? | Electrónica | 2026-01-15 | Se cambia el requisito | Diseño mecánico | 2026-01-19 |
| H-04 | R-09 | R-09 no dice en qué condiciones se mide | Hueco | Corregir | diseño, 5.6 | No consta la temperatura del laboratorio ni la tensión de alimentación. | ¿En qué condiciones se da por bueno? | Diseño mecánico | 2026-08-13 | Se cambia el requisito | Software | 2026-08-18 |
| H-05 | R-11 | La cantidad de «Diodo rectificador» no coincide | Contradicción | Corregir | diseño, 5.1 | La lista de piezas lleva 4 y el diseño habla de 6. | ¿Se corrige la lista o el diseño? | Calidad | 2026-11-30 | Se acepta | Calidad | 2026-12-11 |
| H-06 | R-12 | Falta la tolerancia de «Arandela dentada M4» | Hueco | Corregir | diseño, 5.2 | El plano da la medida nominal y deja la tolerancia en blanco. | ¿Qué tolerancia admite el montaje? | Software | 2026-08-04 | Se acepta | Electrónica | 2026-08-18 |
| H-07 | R-15 | Falta la tolerancia de «Pie de goma» | Hueco | Corregir | diseño, 6.4 | El plano da la medida nominal y deja la tolerancia en blanco. | ¿Qué tolerancia admite el montaje? | Compras | 2025-11-27 | Se cambia el diseño | Diseño mecánico | 2026-01-11 |
| H-08 | R-15 | No se sabe cómo envejece lo que pide R-15 | Duda técnica | Bloquea | diseño, 6.4 | Todas las medidas son de muestras nuevas. | ¿Hace falta medirlo después del ensayo de vida? | Calidad | 2026-06-02 | Se cambia el requisito | Diseño mecánico | 2026-06-25 |
| H-09 | R-18 | R-18 cumple con un margen del 2,3 % | Duda técnica | Corregir | diseño, 6.3 | La medida es 48,83 mV y el límite, 50 mV. | ¿Basta ese margen con el producto envejecido? | Diseño mecánico | 2026-10-16 | Se cambia el requisito | Calidad | 2026-12-03 |
| H-10 | R-20 | El plano y R-20 no dicen lo mismo | Contradicción | Corregir | diseño, 6.6 | El requisito pide 90 % y el plano lleva 108 %. | ¿Cuál de los dos manda? | Diseño mecánico | 2025-11-09 | Se cambia el requisito | Software | 2026-01-21 |
| H-11 | R-21 | Falta la tolerancia de «Microcontrolador de 8 bits» | Hueco | Corregir | diseño, 7.3 | El plano da la medida nominal y deja la tolerancia en blanco. | ¿Qué tolerancia admite el montaje? | Diseño mecánico | 2025-09-09 | Se acepta | Diseño mecánico | 2025-10-28 |
| H-13 | R-28 | R-28 no dice en qué condiciones se mide | Hueco | Corregir | diseño, 8.3 | No consta la temperatura del laboratorio ni la tensión de alimentación. | ¿En qué condiciones se da por bueno? | Compras | 2025-06-16 | Se cambia el diseño | Electrónica | 2025-07-01 |
| H-14 | R-29 | «Varistor» depende de un solo proveedor | Duda técnica | Observación | diseño, 8.3 | Solo la sirve Componentes Levadía, en 25 días. | ¿Se busca una segunda fuente? | Software | 2026-05-25 | Se acepta | Software | 2026-07-31 |
| H-15 | R-29 | El manual redondea el dato de R-29 | Contradicción | Observación | diseño, 8.3 | El manual dice «unos 30 min» y el requisito, 30 min. | ¿Se pone el valor exacto en el manual? | Diseño mecánico | 2026-04-19 | Se cambia el requisito | Compras | 2026-05-09 |
| H-17 | R-33 | R-33 no dice en qué condiciones se mide | Hueco | Corregir | diseño, 10.6 | No consta la temperatura del laboratorio ni la tensión de alimentación. | ¿En qué condiciones se da por bueno? | Software | 2026-07-24 | Se cambia el requisito | Compras | 2026-08-07 |
| H-18 | R-35 | R-35 no dice en qué condiciones se mide | Hueco | Corregir | diseño, 10.2 | No consta la temperatura del laboratorio ni la tensión de alimentación. | ¿En qué condiciones se da por bueno? | Electrónica | 2025-08-16 | Se cambia el requisito | Diseño mecánico | 2025-09-19 |

## Puntos abiertos

- Hallazgos abiertos: 3 de 18.
- La columna «Dónde» remite a un documento de diseño que no está en `material`.

## Historial

| Versión | Fecha | Qué cambia | Propuesta |
| ------- | ----- | ---------- | --------- |
| 1       | 2026-12-17 | Primera versión, sacada de la hoja «Hallazgos» en el original |           |
