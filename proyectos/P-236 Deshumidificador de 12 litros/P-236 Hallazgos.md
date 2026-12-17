---
tipo: documento
proyecto: "[[P-236 Deshumidificador de 12 litros]]"
departamento:
version: 1
original: "[[CLING-cartera-40-productos.xlsx]]"
---

Hallazgos sobre los requisitos de [[P-236 Requisitos]].

## Abiertos

| Hallazgo | Requisito | Frase | Tipo | Gravedad | Dónde | Qué se ve | Pregunta | Lo vio | Abierto |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| H-03 | R-02 | R-02 cumple con un margen del 3,2 % | Duda técnica | Corregir | diseño, 4.3 | La medida es 103,2 mm y el límite, 100 mm. | ¿Basta ese margen con el producto envejecido? | Diseño mecánico | 2026-01-24 |
| H-09 | R-07 | El plano y R-07 no dicen lo mismo | Contradicción | Corregir | diseño, 4.3 | El requisito pide 25000 ciclos y el plano lleva 30000 ciclos. | ¿Cuál de los dos manda? | Calidad | 2026-05-27 |
| H-13 | R-13 | Falta la tolerancia de «Resistencia de 1 %» | Hueco | Corregir | diseño, 6.2 | El plano da la medida nominal y deja la tolerancia en blanco. | ¿Qué tolerancia admite el montaje? | Software | 2026-05-31 |
| H-16 | R-15 | R-15 no dice en qué condiciones se mide | Hueco | Corregir | diseño, 6.2 | No consta la temperatura del laboratorio ni la tensión de alimentación. | ¿En qué condiciones se da por bueno? | Software | 2026-01-28 |

## Cerrados

| Hallazgo | Requisito | Frase | Tipo | Gravedad | Dónde | Qué se ve | Pregunta | Lo vio | Abierto | Decisión | Decide | Cerrado |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| H-01 | R-01 | La cantidad de «Condensador electrolítico» no coincide | Contradicción | Corregir | diseño, 4.3 | La lista de piezas lleva 4 y el diseño habla de 5. | ¿Se corrige la lista o el diseño? | Software | 2026-04-20 | Se acepta | Diseño mecánico | 2026-05-26 |
| H-02 | R-02 | La cantidad de «Mazo de cables interno» no coincide | Contradicción | Corregir | diseño, 4.3 | La lista de piezas lleva 1 y el diseño habla de 2. | ¿Se corrige la lista o el diseño? | Electrónica | 2026-04-17 | Se acepta | Electrónica | 2026-05-31 |
| H-04 | R-03 | «Tornillo M3 × 8» depende de un solo proveedor | Duda técnica | Observación | diseño, 4.6 | Solo la sirve Plásticos Noreste, en 12 días. | ¿Se busca una segunda fuente? | Software | 2026-09-09 | Se acepta | Calidad | 2026-11-08 |
| H-05 | R-04 | R-04 no dice en qué condiciones se mide | Hueco | Corregir | diseño, 4.2 | No consta la temperatura del laboratorio ni la tensión de alimentación. | ¿En qué condiciones se da por bueno? | Calidad | 2026-02-24 | Se acepta | Electrónica | 2026-04-17 |
| H-06 | R-05 | El plano y R-05 no dicen lo mismo | Contradicción | Corregir | diseño, 4.4 | El requisito pide 0,4 mm y el plano lleva 0,44 mm. | ¿Cuál de los dos manda? | Software | 2026-08-15 | Se cambia el diseño | Diseño mecánico | 2026-10-03 |
| H-07 | R-06 | «Varistor» depende de un solo proveedor | Duda técnica | Observación | diseño, 4.6 | Solo la sirve Pulsadores Trigal, en 5 días. | ¿Se busca una segunda fuente? | Diseño mecánico | 2026-09-06 | Se cambia el diseño | Calidad | 2026-10-29 |
| H-08 | R-06 | El manual redondea el dato de R-06 | Contradicción | Observación | diseño, 4.6 | El manual dice «unos 8 N·m» y el requisito, 8 N·m. | ¿Se pone el valor exacto en el manual? | Diseño mecánico | 2026-07-06 | Se acepta | Compras | 2026-07-14 |
| H-10 | R-09 | La cantidad de «Carcasa superior» no coincide | Contradicción | Corregir | diseño, 5.5 | La lista de piezas lleva 1 y el diseño habla de 3. | ¿Se corrige la lista o el diseño? | Electrónica | 2026-07-31 | Se acepta | Calidad | 2026-08-24 |
| H-11 | R-09 | «Condensador electrolítico» depende de un solo proveedor | Duda técnica | Observación | diseño, 5.5 | Solo la sirve Cableados Entrerríos, en 15 días. | ¿Se busca una segunda fuente? | Electrónica | 2025-10-16 | Se acepta | Calidad | 2025-12-07 |
| H-12 | R-12 | No se sabe cómo envejece lo que pide R-12 | Duda técnica | Corregir | diseño, 5.1 | Todas las medidas son de muestras nuevas. | ¿Hace falta medirlo después del ensayo de vida? | Software | 2026-03-05 | Se cambia el requisito | Software | 2026-03-13 |
| H-14 | R-14 | El manual redondea el dato de R-14 | Contradicción | Observación | diseño, 6.1 | El manual dice «unos 0 W» y el requisito, 0,5 W. | ¿Se pone el valor exacto en el manual? | Diseño mecánico | 2026-12-11 | Se cambia el diseño | Electrónica | 2026-12-11 |
| H-15 | R-15 | No se sabe cómo envejece lo que pide R-15 | Duda técnica | Bloquea | diseño, 6.2 | Todas las medidas son de muestras nuevas. | ¿Hace falta medirlo después del ensayo de vida? | Electrónica | 2026-05-01 | Se acepta | Calidad | 2026-05-03 |
| H-17 | R-22 | La cantidad de «Diodo rectificador» no coincide | Contradicción | Corregir | diseño, 7.6 | La lista de piezas lleva 4 y el diseño habla de 5. | ¿Se corrige la lista o el diseño? | Software | 2026-06-25 | Se cambia el requisito | Diseño mecánico | 2026-09-07 |
| H-18 | R-23 | El precio de «Cable de red con clavija» está sin confirmar | Hueco | Observación | diseño, 7.5 | Los 10,32 € salen de una oferta sin fecha. | ¿Quién pide una oferta nueva? | Software | 2025-11-25 | Se cambia el requisito | Diseño mecánico | 2025-12-08 |
| H-19 | R-23 | El manual redondea el dato de R-23 | Contradicción | Observación | diseño, 7.5 | El manual dice «unos 1000 eventos» y el requisito, 1000 eventos. | ¿Se pone el valor exacto en el manual? | Calidad | 2026-11-03 | Se cambia el diseño | Compras | 2026-12-11 |
| H-20 | R-25 | Falta la tolerancia de «Carcasa superior» | Hueco | Corregir | diseño, 7.1 | El plano da la medida nominal y deja la tolerancia en blanco. | ¿Qué tolerancia admite el montaje? | Compras | 2026-07-08 | Se cambia el requisito | Electrónica | 2026-08-01 |
| H-21 | R-29 | «Sensor de temperatura» depende de un solo proveedor | Duda técnica | Observación | diseño, 8.1 | Solo la sirve Sondas Térmicas Retama, en 45 días. | ¿Se busca una segunda fuente? | Electrónica | 2026-03-22 | Se cambia el requisito | Compras | 2026-04-12 |
| H-22 | R-30 | R-30 no dice en qué condiciones se mide | Hueco | Corregir | diseño, 9.2 | No consta la temperatura del laboratorio ni la tensión de alimentación. | ¿En qué condiciones se da por bueno? | Calidad | 2026-07-11 | Se cambia el diseño | Software | 2026-08-02 |
| H-23 | R-32 | El precio de «Casquillo de bronce» está sin confirmar | Hueco | Observación | diseño, 9.4 | Los 1,66 € salen de una oferta sin fecha. | ¿Quién pide una oferta nueva? | Electrónica | 2026-11-17 | Se acepta | Compras | 2026-12-11 |
| H-24 | R-33 | No se sabe cómo envejece lo que pide R-33 | Duda técnica | Corregir | diseño, 10.1 | Todas las medidas son de muestras nuevas. | ¿Hace falta medirlo después del ensayo de vida? | Diseño mecánico | 2026-03-09 | Se cambia el requisito | Diseño mecánico | 2026-04-26 |

## Puntos abiertos

- Hallazgos abiertos: 4 de 24.
- La columna «Dónde» remite a un documento de diseño que no está en `material`.

## Historial

| Versión | Fecha | Qué cambia | Propuesta |
| ------- | ----- | ---------- | --------- |
| 1       | 2026-12-17 | Primera versión, sacada de la hoja «Hallazgos» en el original |           |
