---
tipo: documento
proyecto: "[[P-201 Tostadora de cuatro ranuras]]"
departamento:
version: 1
original: "[[CLING-cartera-40-productos.xlsx]]"
---

Hallazgos sobre los requisitos de [[P-201 Requisitos]].

## Abiertos

| Hallazgo | Requisito | Frase | Tipo | Gravedad | Dónde | Qué se ve | Pregunta | Lo vio | Abierto |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| H-01 | R-01 | «Conector de cuatro vías» depende de un solo proveedor | Duda técnica | Observación | diseño, 4.5 | Solo la sirve Motores Pequeños Duero Alto, en 5 días. | ¿Se busca una segunda fuente? | Calidad | 2026-11-06 |
| H-02 | R-02 | R-02 no dice en qué condiciones se mide | Hueco | Corregir | diseño, 4.1 | No consta la temperatura del laboratorio ni la tensión de alimentación. | ¿En qué condiciones se da por bueno? | Calidad | 2026-10-06 |
| H-03 | R-02 | El precio de «Tornillo M4 × 12» está sin confirmar | Hueco | Observación | diseño, 4.1 | Los 0,04 € salen de una oferta sin fecha. | ¿Quién pide una oferta nueva? | Compras | 2026-12-11 |
| H-05 | R-06 | El precio de «Carcasa inferior» está sin confirmar | Hueco | Observación | diseño, 4.5 | Los 1,96 € salen de una oferta sin fecha. | ¿Quién pide una oferta nueva? | Calidad | 2026-11-11 |
| H-06 | R-07 | La cantidad de «Arandela dentada M4» no coincide | Contradicción | Corregir | diseño, 4.4 | La lista de piezas lleva 8 y el diseño habla de 9. | ¿Se corrige la lista o el diseño? | Diseño mecánico | 2026-10-16 |
| H-07 | R-08 | El manual redondea el dato de R-08 | Contradicción | Observación | diseño, 4.1 | El manual dice «unos 20 N» y el requisito, 20 N. | ¿Se pone el valor exacto en el manual? | Electrónica | 2026-11-22 |
| H-09 | R-10 | Falta la tolerancia de «Pulsador» | Hueco | Corregir | diseño, 5.4 | El plano da la medida nominal y deja la tolerancia en blanco. | ¿Qué tolerancia admite el montaje? | Compras | 2026-10-22 |
| H-15 | R-17 | El plano y R-17 no dicen lo mismo | Contradicción | Corregir | diseño, 6.1 | El requisito pide 4,75 V y el plano lleva 5,7 V. | ¿Cuál de los dos manda? | Calidad | 2026-10-18 |
| H-16 | R-19 | El plano y R-19 no dicen lo mismo | Contradicción | Corregir | diseño, 6.6 | El requisito pide 20 °C y el plano lleva 25 °C. | ¿Cuál de los dos manda? | Diseño mecánico | 2026-11-28 |
| H-17 | R-19 | «Sensor de temperatura» depende de un solo proveedor | Duda técnica | Observación | diseño, 6.6 | Solo la sirve Transformadores Peñalara Baja, en 12 días. | ¿Se busca una segunda fuente? | Compras | 2026-11-19 |
| H-20 | R-25 | La cantidad de «Fusible térmico» no coincide | Contradicción | Corregir | diseño, 7.1 | La lista de piezas lleva 1 y el diseño habla de 2. | ¿Se corrige la lista o el diseño? | Software | 2026-11-29 |
| H-23 | R-30 | No se sabe cómo envejece lo que pide R-30 | Duda técnica | Corregir | diseño, 9.1 | Todas las medidas son de muestras nuevas. | ¿Hace falta medirlo después del ensayo de vida? | Diseño mecánico | 2026-10-21 |

## Cerrados

| Hallazgo | Requisito | Frase | Tipo | Gravedad | Dónde | Qué se ve | Pregunta | Lo vio | Abierto | Decisión | Decide | Cerrado |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| H-04 | R-04 | El precio de «Pulsador» está sin confirmar | Hueco | Observación | diseño, 4.6 | Los 0,21 € salen de una oferta sin fecha. | ¿Quién pide una oferta nueva? | Diseño mecánico | 2026-10-08 | Se cambia el requisito | Electrónica | 2026-11-02 |
| H-08 | R-09 | R-09 no dice en qué condiciones se mide | Hueco | Corregir | diseño, 5.1 | No consta la temperatura del laboratorio ni la tensión de alimentación. | ¿En qué condiciones se da por bueno? | Software | 2026-12-09 | Se cambia el diseño | Diseño mecánico | 2026-12-11 |
| H-10 | R-11 | No se sabe cómo envejece lo que pide R-11 | Duda técnica | Corregir | diseño, 5.6 | Todas las medidas son de muestras nuevas. | ¿Hace falta medirlo después del ensayo de vida? | Diseño mecánico | 2026-10-12 | Se cambia el diseño | Diseño mecánico | 2026-12-08 |
| H-11 | R-12 | Falta la tolerancia de «Tornillo M4 × 12» | Hueco | Corregir | diseño, 5.2 | El plano da la medida nominal y deja la tolerancia en blanco. | ¿Qué tolerancia admite el montaje? | Software | 2026-10-08 | Se acepta | Electrónica | 2026-11-07 |
| H-12 | R-12 | El plano y R-12 no dicen lo mismo | Contradicción | Corregir | diseño, 5.2 | El requisito pide 120 s y el plano lleva 108 s. | ¿Cuál de los dos manda? | Electrónica | 2026-11-21 | Se cambia el requisito | Compras | 2026-11-27 |
| H-13 | R-14 | No se sabe cómo envejece lo que pide R-14 | Duda técnica | Corregir | diseño, 6.4 | Todas las medidas son de muestras nuevas. | ¿Hace falta medirlo después del ensayo de vida? | Calidad | 2026-11-05 | Se cambia el diseño | Compras | 2026-12-11 |
| H-14 | R-14 | La cantidad de «Mazo de cables interno» no coincide | Contradicción | Corregir | diseño, 6.4 | La lista de piezas lleva 1 y el diseño habla de 3. | ¿Se corrige la lista o el diseño? | Calidad | 2026-11-16 | Se acepta | Software | 2026-12-04 |
| H-18 | R-21 | El plano y R-21 no dicen lo mismo | Contradicción | Corregir | diseño, 7.1 | El requisito pide 150 ms y el plano lleva 165 ms. | ¿Cuál de los dos manda? | Software | 2026-11-21 | Se cambia el diseño | Software | 2026-11-23 |
| H-19 | R-23 | «Diodo rectificador» depende de un solo proveedor | Duda técnica | Observación | diseño, 7.4 | Solo la sirve Placas Nordeste, en 20 días. | ¿Se busca una segunda fuente? | Calidad | 2026-10-25 | Se cambia el requisito | Electrónica | 2026-11-27 |
| H-21 | R-28 | R-28 cumple con un margen del 3,6 % | Duda técnica | Corregir | diseño, 8.3 | La medida es 10,36 min y el límite, 10 min. | ¿Basta ese margen con el producto envejecido? | Diseño mecánico | 2026-10-13 | Se acepta | Software | 2026-12-04 |
| H-22 | R-29 | El precio de «Relé de 12 V» está sin confirmar | Hueco | Observación | diseño, 8.3 | Los 0,82 € salen de una oferta sin fecha. | ¿Quién pide una oferta nueva? | Compras | 2026-10-05 | Se acepta | Electrónica | 2026-10-17 |
| H-24 | R-33 | R-33 no dice en qué condiciones se mide | Hueco | Corregir | diseño, 10.4 | No consta la temperatura del laboratorio ni la tensión de alimentación. | ¿En qué condiciones se da por bueno? | Software | 2026-11-07 | Se cambia el diseño | Compras | 2026-12-11 |

## Puntos abiertos

- Hallazgos abiertos: 12 de 24.
- La columna «Dónde» remite a un documento de diseño que no está en `material`.

## Historial

| Versión | Fecha | Qué cambia | Propuesta |
| ------- | ----- | ---------- | --------- |
| 1       | 2026-12-17 | Primera versión, sacada de la hoja «Hallazgos» en el original |           |
