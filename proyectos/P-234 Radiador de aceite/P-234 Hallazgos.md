---
tipo: documento
proyecto: "[[P-234 Radiador de aceite]]"
departamento:
version: 1
original: "[[CLING-cartera-40-productos.xlsx]]"
---

Hallazgos sobre los requisitos de [[P-234 Requisitos]].

## Abiertos

| Hallazgo | Requisito | Frase | Tipo | Gravedad | Dónde | Qué se ve | Pregunta | Lo vio | Abierto |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| H-09 | R-14 | El plano y R-14 no dicen lo mismo | Contradicción | Corregir | diseño, 6.4 | El requisito pide 0,5 W y el plano lleva 0,55 W. | ¿Cuál de los dos manda? | Software | 2026-10-26 |
| H-13 | R-19 | No se sabe cómo envejece lo que pide R-19 | Duda técnica | Corregir | diseño, 6.4 | Todas las medidas son de muestras nuevas. | ¿Hace falta medirlo después del ensayo de vida? | Software | 2026-11-12 |
| H-14 | R-19 | No se sabe cómo envejece lo que pide R-19 | Duda técnica | Corregir | diseño, 6.4 | Todas las medidas son de muestras nuevas. | ¿Hace falta medirlo después del ensayo de vida? | Diseño mecánico | 2026-10-18 |
| H-16 | R-23 | El manual redondea el dato de R-23 | Contradicción | Observación | diseño, 7.5 | El manual dice «unos 1000 eventos» y el requisito, 1000 eventos. | ¿Se pone el valor exacto en el manual? | Calidad | 2026-11-15 |
| H-17 | R-24 | Falta la tolerancia de «Zumbador» | Hueco | Corregir | diseño, 7.4 | El plano da la medida nominal y deja la tolerancia en blanco. | ¿Qué tolerancia admite el montaje? | Electrónica | 2026-11-01 |
| H-20 | R-28 | «Resistencia de 1 %» depende de un solo proveedor | Duda técnica | Observación | diseño, 8.3 | Solo la sirve Relés y Mandos Orvalle, en 60 días. | ¿Se busca una segunda fuente? | Electrónica | 2026-10-26 |
| H-22 | R-33 | La cantidad de «Pulsador» no coincide | Contradicción | Corregir | diseño, 10.3 | La lista de piezas lleva 3 y el diseño habla de 5. | ¿Se corrige la lista o el diseño? | Compras | 2026-11-01 |
| H-24 | R-35 | «Condensador electrolítico» depende de un solo proveedor | Duda técnica | Observación | diseño, 10.4 | Solo la sirve Componentes Levadía, en 25 días. | ¿Se busca una segunda fuente? | Software | 2026-11-27 |

## Cerrados

| Hallazgo | Requisito | Frase | Tipo | Gravedad | Dónde | Qué se ve | Pregunta | Lo vio | Abierto | Decisión | Decide | Cerrado |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| H-01 | R-02 | El precio de «Caja de cartón» está sin confirmar | Hueco | Observación | diseño, 4.3 | Los 1 € salen de una oferta sin fecha. | ¿Quién pide una oferta nueva? | Diseño mecánico | 2026-10-10 | Se cambia el diseño | Software | 2026-12-11 |
| H-02 | R-04 | El manual redondea el dato de R-04 | Contradicción | Observación | diseño, 4.1 | El manual dice «unos 2 mm» y el requisito, 1,5 mm. | ¿Se pone el valor exacto en el manual? | Electrónica | 2026-10-31 | Se cambia el requisito | Compras | 2026-12-11 |
| H-03 | R-09 | El precio de «Sensor de temperatura» está sin confirmar | Hueco | Observación | diseño, 5.6 | Los 1,39 € salen de una oferta sin fecha. | ¿Quién pide una oferta nueva? | Calidad | 2026-10-26 | Se cambia el requisito | Diseño mecánico | 2026-12-11 |
| H-04 | R-10 | Falta la tolerancia de «Fusible térmico» | Hueco | Corregir | diseño, 5.1 | El plano da la medida nominal y deja la tolerancia en blanco. | ¿Qué tolerancia admite el montaje? | Compras | 2026-10-09 | Se acepta | Electrónica | 2026-12-05 |
| H-05 | R-11 | El precio de «Carcasa superior» está sin confirmar | Hueco | Observación | diseño, 5.6 | Los 2,86 € salen de una oferta sin fecha. | ¿Quién pide una oferta nueva? | Calidad | 2026-10-07 | Se cambia el diseño | Compras | 2026-10-19 |
| H-06 | R-12 | «Carcasa inferior» depende de un solo proveedor | Duda técnica | Observación | diseño, 5.2 | Solo la sirve Aceros Montequinto, en 45 días. | ¿Se busca una segunda fuente? | Calidad | 2026-10-25 | Se cambia el requisito | Electrónica | 2026-12-11 |
| H-07 | R-13 | R-13 no dice en qué condiciones se mide | Hueco | Corregir | diseño, 6.5 | No consta la temperatura del laboratorio ni la tensión de alimentación. | ¿En qué condiciones se da por bueno? | Diseño mecánico | 2026-11-29 | Se cambia el requisito | Software | 2026-12-11 |
| H-08 | R-13 | El manual redondea el dato de R-13 | Contradicción | Observación | diseño, 6.5 | El manual dice «unos 2000 W» y el requisito, 2000 W. | ¿Se pone el valor exacto en el manual? | Compras | 2026-11-08 | Se cambia el requisito | Electrónica | 2026-12-01 |
| H-10 | R-15 | Falta la tolerancia de «Soporte de chapa plegada» | Hueco | Corregir | diseño, 6.4 | El plano da la medida nominal y deja la tolerancia en blanco. | ¿Qué tolerancia admite el montaje? | Software | 2026-11-06 | Se cambia el diseño | Electrónica | 2026-11-22 |
| H-11 | R-16 | «Mazo de cables interno» depende de un solo proveedor | Duda técnica | Observación | diseño, 6.3 | Solo la sirve Conectores Brisamar, en 3 días. | ¿Se busca una segunda fuente? | Compras | 2026-11-17 | Se acepta | Diseño mecánico | 2026-12-11 |
| H-12 | R-18 | «Regulador de 12 V» depende de un solo proveedor | Duda técnica | Observación | diseño, 6.4 | Solo la sirve Circuitos Valdemora, en 60 días. | ¿Se busca una segunda fuente? | Software | 2026-10-20 | Se cambia el diseño | Electrónica | 2026-12-11 |
| H-15 | R-21 | Falta la tolerancia de «Eje de acero de 6 mm» | Hueco | Corregir | diseño, 7.6 | El plano da la medida nominal y deja la tolerancia en blanco. | ¿Qué tolerancia admite el montaje? | Software | 2026-10-22 | Se acepta | Electrónica | 2026-12-11 |
| H-18 | R-24 | «Mazo de cables interno» depende de un solo proveedor | Duda técnica | Observación | diseño, 7.4 | Solo la sirve Conectores Brisamar, en 3 días. | ¿Se busca una segunda fuente? | Calidad | 2026-11-11 | Se cambia el diseño | Compras | 2026-12-11 |
| H-19 | R-25 | «Carcasa superior» depende de un solo proveedor | Duda técnica | Observación | diseño, 7.5 | Solo la sirve Plásticos Noreste, en 12 días. | ¿Se busca una segunda fuente? | Software | 2026-11-06 | Se cambia el requisito | Software | 2026-12-07 |
| H-21 | R-29 | La cantidad de «Fusible térmico» no coincide | Contradicción | Corregir | diseño, 8.1 | La lista de piezas lleva 1 y el diseño habla de 3. | ¿Se corrige la lista o el diseño? | Electrónica | 2026-12-10 | Se cambia el requisito | Electrónica | 2026-12-11 |
| H-23 | R-34 | R-34 no cumple en la muestra M03 | Duda técnica | Bloquea | diseño, 10.1 | La medida es 42 pasadas y el límite, 50 pasadas. | ¿Ha fallado la muestra, el método o el diseño? | Compras | 2026-11-12 | Se cambia el requisito | Electrónica | 2026-12-11 |
| H-25 | R-35 | El plano y R-35 no dicen lo mismo | Contradicción | Corregir | diseño, 10.4 | El requisito pide 10 años y el plano lleva 9 años. | ¿Cuál de los dos manda? | Software | 2026-11-30 | Se cambia el diseño | Compras | 2026-12-11 |

## Puntos abiertos

- Hallazgos abiertos: 8 de 25.
- La columna «Dónde» remite a un documento de diseño que no está en `material`.

## Historial

| Versión | Fecha | Qué cambia | Propuesta |
| ------- | ----- | ---------- | --------- |
| 1       | 2026-12-17 | Primera versión, sacada de la hoja «Hallazgos» en el original |           |
