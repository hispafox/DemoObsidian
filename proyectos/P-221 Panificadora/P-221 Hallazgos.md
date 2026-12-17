---
tipo: documento
proyecto: "[[P-221 Panificadora]]"
departamento:
version: 1
original: "[[CLING-cartera-40-productos.xlsx]]"
---

Hallazgos sobre los requisitos de [[P-221 Requisitos]].

## Abiertos

| Hallazgo | Requisito | Frase | Tipo | Gravedad | Dónde | Qué se ve | Pregunta | Lo vio | Abierto |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| H-02 | R-02 | «Diodo rectificador» depende de un solo proveedor | Duda técnica | Observación | diseño, 4.4 | Solo la sirve Transformadores Peñalara Baja, en 12 días. | ¿Se busca una segunda fuente? | Diseño mecánico | 2026-05-29 |
| H-03 | R-02 | Falta la tolerancia de «Varistor» | Hueco | Corregir | diseño, 4.4 | El plano da la medida nominal y deja la tolerancia en blanco. | ¿Qué tolerancia admite el montaje? | Electrónica | 2026-07-25 |
| H-04 | R-05 | Falta la tolerancia de «Arandela dentada M4» | Hueco | Corregir | diseño, 4.5 | El plano da la medida nominal y deja la tolerancia en blanco. | ¿Qué tolerancia admite el montaje? | Electrónica | 2026-12-06 |
| H-08 | R-12 | La cantidad de «Muelle de retorno» no coincide | Contradicción | Corregir | diseño, 5.5 | La lista de piezas lleva 2 y el diseño habla de 4. | ¿Se corrige la lista o el diseño? | Diseño mecánico | 2026-07-25 |
| H-09 | R-14 | La cantidad de «Carcasa superior» no coincide | Contradicción | Corregir | diseño, 6.5 | La lista de piezas lleva 1 y el diseño habla de 3. | ¿Se corrige la lista o el diseño? | Diseño mecánico | 2026-10-29 |
| H-10 | R-15 | No se sabe cómo envejece lo que pide R-15 | Duda técnica | Bloquea | diseño, 6.5 | Todas las medidas son de muestras nuevas. | ¿Hace falta medirlo después del ensayo de vida? | Electrónica | 2026-10-19 |
| H-12 | R-16 | R-16 no dice en qué condiciones se mide | Hueco | Corregir | diseño, 6.2 | No consta la temperatura del laboratorio ni la tensión de alimentación. | ¿En qué condiciones se da por bueno? | Software | 2026-07-12 |
| H-15 | R-21 | El precio de «Pulsador» está sin confirmar | Hueco | Observación | diseño, 7.1 | Los 0,39 € salen de una oferta sin fecha. | ¿Quién pide una oferta nueva? | Electrónica | 2026-06-02 |
| H-16 | R-21 | Falta la tolerancia de «Carcasa superior» | Hueco | Corregir | diseño, 7.1 | El plano da la medida nominal y deja la tolerancia en blanco. | ¿Qué tolerancia admite el montaje? | Calidad | 2026-06-06 |
| H-17 | R-24 | R-24 no cumple en la muestra M03 | Duda técnica | Bloquea | diseño, 7.1 | La medida es 1,81 °C y el límite, 1,5 °C. | ¿Ha fallado la muestra, el método o el diseño? | Calidad | 2026-06-09 |
| H-18 | R-27 | Falta la tolerancia de «Muelle de retorno» | Hueco | Corregir | diseño, 8.3 | El plano da la medida nominal y deja la tolerancia en blanco. | ¿Qué tolerancia admite el montaje? | Compras | 2026-12-03 |
| H-19 | R-30 | El precio de «LED indicador» está sin confirmar | Hueco | Observación | diseño, 9.1 | Los 0,09 € salen de una oferta sin fecha. | ¿Quién pide una oferta nueva? | Calidad | 2026-08-26 |
| H-22 | R-34 | La cantidad de «Eje de acero de 6 mm» no coincide | Contradicción | Corregir | diseño, 10.3 | La lista de piezas lleva 1 y el diseño habla de 2. | ¿Se corrige la lista o el diseño? | Calidad | 2026-08-16 |

## Cerrados

| Hallazgo | Requisito | Frase | Tipo | Gravedad | Dónde | Qué se ve | Pregunta | Lo vio | Abierto | Decisión | Decide | Cerrado |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| H-01 | R-01 | El precio de «Etiqueta de características» está sin confirmar | Hueco | Observación | diseño, 4.6 | Los 0,09 € salen de una oferta sin fecha. | ¿Quién pide una oferta nueva? | Calidad | 2026-07-03 | Se acepta | Software | 2026-08-19 |
| H-05 | R-06 | El plano y R-06 no dicen lo mismo | Contradicción | Corregir | diseño, 4.3 | El requisito pide 8 N·m y el plano lleva 8,8 N·m. | ¿Cuál de los dos manda? | Compras | 2026-07-14 | Se acepta | Electrónica | 2026-07-28 |
| H-06 | R-10 | R-10 no dice en qué condiciones se mide | Hueco | Corregir | diseño, 5.6 | No consta la temperatura del laboratorio ni la tensión de alimentación. | ¿En qué condiciones se da por bueno? | Compras | 2026-06-28 | Se cambia el requisito | Software | 2026-08-02 |
| H-07 | R-11 | R-11 no dice en qué condiciones se mide | Hueco | Corregir | diseño, 5.5 | No consta la temperatura del laboratorio ni la tensión de alimentación. | ¿En qué condiciones se da por bueno? | Calidad | 2026-11-29 | Se cambia el diseño | Diseño mecánico | 2026-12-11 |
| H-11 | R-15 | No se sabe cómo envejece lo que pide R-15 | Duda técnica | Bloquea | diseño, 6.5 | Todas las medidas son de muestras nuevas. | ¿Hace falta medirlo después del ensayo de vida? | Compras | 2026-05-27 | Se cambia el requisito | Electrónica | 2026-06-20 |
| H-13 | R-16 | El manual redondea el dato de R-16 | Contradicción | Observación | diseño, 6.2 | El manual dice «unos 0 Ω» y el requisito, 0,1 Ω. | ¿Se pone el valor exacto en el manual? | Software | 2026-06-10 | Se acepta | Compras | 2026-08-10 |
| H-14 | R-19 | El manual redondea el dato de R-19 | Contradicción | Observación | diseño, 6.2 | El manual dice «unos 20 °C» y el requisito, 20 °C. | ¿Se pone el valor exacto en el manual? | Software | 2026-09-30 | Se acepta | Compras | 2026-10-16 |
| H-20 | R-32 | R-32 no dice en qué condiciones se mide | Hueco | Corregir | diseño, 9.4 | No consta la temperatura del laboratorio ni la tensión de alimentación. | ¿En qué condiciones se da por bueno? | Electrónica | 2026-09-16 | Se cambia el diseño | Compras | 2026-11-21 |
| H-21 | R-32 | El manual redondea el dato de R-32 | Contradicción | Observación | diseño, 9.4 | El manual dice «unos 4 ref.» y el requisito, 4 ref.. | ¿Se pone el valor exacto en el manual? | Software | 2026-09-10 | Se acepta | Software | 2026-10-19 |

## Puntos abiertos

- Hallazgos abiertos: 13 de 22.
- Abiertos que bloquean: H-10, H-17.
- La columna «Dónde» remite a un documento de diseño que no está en `material`.

## Historial

| Versión | Fecha | Qué cambia | Propuesta |
| ------- | ----- | ---------- | --------- |
| 1       | 2026-12-17 | Primera versión, sacada de la hoja «Hallazgos» en el original |           |
