---
tipo: documento
proyecto: "[[P-232 Ventilador de techo]]"
departamento:
version: 1
original: "[[CLING-cartera-40-productos.xlsx]]"
---

Hallazgos sobre los requisitos de [[P-232 Requisitos]].

## Abiertos

| Hallazgo | Requisito | Frase | Tipo | Gravedad | Dónde | Qué se ve | Pregunta | Lo vio | Abierto |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| H-01 | R-03 | R-03 no cumple en la muestra M03 | Duda técnica | Bloquea | diseño, 4.2 | La medida es 844,87 N y el límite, 900 N. | ¿Ha fallado la muestra, el método o el diseño? | Diseño mecánico | 2026-02-20 |
| H-03 | R-08 | No se sabe cómo envejece lo que pide R-08 | Duda técnica | Corregir | diseño, 4.5 | Todas las medidas son de muestras nuevas. | ¿Hace falta medirlo después del ensayo de vida? | Electrónica | 2025-04-21 |
| H-08 | R-17 | «Zumbador» depende de un solo proveedor | Duda técnica | Observación | diseño, 6.1 | Solo la sirve Baterías Altamar, en 12 días. | ¿Se busca una segunda fuente? | Diseño mecánico | 2025-08-20 |
| H-13 | R-25 | Falta la tolerancia de «Fusible térmico» | Hueco | Corregir | diseño, 7.3 | El plano da la medida nominal y deja la tolerancia en blanco. | ¿Qué tolerancia admite el montaje? | Diseño mecánico | 2025-08-16 |
| H-16 | R-29 | El plano y R-29 no dicen lo mismo | Contradicción | Corregir | diseño, 8.3 | El requisito pide 30 min y el plano lleva 24 min. | ¿Cuál de los dos manda? | Diseño mecánico | 2026-01-11 |
| H-17 | R-31 | El manual redondea el dato de R-31 | Contradicción | Observación | diseño, 9.1 | El manual dice «unos 59 €» y el requisito, 59 €. | ¿Se pone el valor exacto en el manual? | Diseño mecánico | 2025-05-15 |
| H-18 | R-31 | La cantidad de «Sensor de temperatura» no coincide | Contradicción | Corregir | diseño, 9.1 | La lista de piezas lleva 2 y el diseño habla de 3. | ¿Se corrige la lista o el diseño? | Calidad | 2026-12-04 |
| H-20 | R-32 | El plano y R-32 no dicen lo mismo | Contradicción | Corregir | diseño, 9.2 | El requisito pide 4 ref. y el plano lleva 4,8 ref.. | ¿Cuál de los dos manda? | Software | 2024-11-14 |

## Cerrados

| Hallazgo | Requisito | Frase | Tipo | Gravedad | Dónde | Qué se ve | Pregunta | Lo vio | Abierto | Decisión | Decide | Cerrado |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| H-02 | R-03 | R-03 no dice en qué condiciones se mide | Hueco | Corregir | diseño, 4.2 | No consta la temperatura del laboratorio ni la tensión de alimentación. | ¿En qué condiciones se da por bueno? | Calidad | 2026-06-03 | Se acepta | Calidad | 2026-06-22 |
| H-04 | R-12 | R-12 cumple con un margen del 5 % | Duda técnica | Corregir | diseño, 5.6 | La medida es 113,95 s y el límite, 120 s. | ¿Basta ese margen con el producto envejecido? | Electrónica | 2025-03-16 | Se acepta | Software | 2025-04-16 |
| H-05 | R-13 | El plano y R-13 no dicen lo mismo | Contradicción | Corregir | diseño, 6.6 | El requisito pide 65 W y el plano lleva 71,5 W. | ¿Cuál de los dos manda? | Compras | 2025-07-01 | Se cambia el diseño | Electrónica | 2025-09-14 |
| H-06 | R-14 | La cantidad de «Casquillo de bronce» no coincide | Contradicción | Corregir | diseño, 6.4 | La lista de piezas lleva 2 y el diseño habla de 3. | ¿Se corrige la lista o el diseño? | Diseño mecánico | 2026-09-06 | Se cambia el diseño | Electrónica | 2026-09-11 |
| H-07 | R-15 | El precio de «Etiqueta de características» está sin confirmar | Hueco | Observación | diseño, 6.4 | Los 0,08 € salen de una oferta sin fecha. | ¿Quién pide una oferta nueva? | Electrónica | 2026-08-31 | Se cambia el diseño | Calidad | 2026-09-05 |
| H-09 | R-22 | La cantidad de «Diodo rectificador» no coincide | Contradicción | Corregir | diseño, 7.4 | La lista de piezas lleva 4 y el diseño habla de 6. | ¿Se corrige la lista o el diseño? | Electrónica | 2026-05-08 | Se cambia el requisito | Calidad | 2026-05-17 |
| H-10 | R-22 | No se sabe cómo envejece lo que pide R-22 | Duda técnica | Bloquea | diseño, 7.4 | Todas las medidas son de muestras nuevas. | ¿Hace falta medirlo después del ensayo de vida? | Software | 2026-02-07 | Se acepta | Electrónica | 2026-02-20 |
| H-11 | R-23 | El manual redondea el dato de R-23 | Contradicción | Observación | diseño, 7.5 | El manual dice «unos 1000 eventos» y el requisito, 1000 eventos. | ¿Se pone el valor exacto en el manual? | Calidad | 2026-08-28 | Se cambia el requisito | Electrónica | 2026-10-08 |
| H-12 | R-24 | Falta la tolerancia de «Regulador de 5 V» | Hueco | Corregir | diseño, 7.4 | El plano da la medida nominal y deja la tolerancia en blanco. | ¿Qué tolerancia admite el montaje? | Electrónica | 2025-09-26 | Se cambia el requisito | Software | 2025-09-27 |
| H-14 | R-28 | El plano y R-28 no dicen lo mismo | Contradicción | Corregir | diseño, 8.4 | El requisito pide 10 min y el plano lleva 9 min. | ¿Cuál de los dos manda? | Software | 2026-11-21 | Se cambia el requisito | Diseño mecánico | 2026-12-11 |
| H-15 | R-29 | El precio de «Muelle de retorno» está sin confirmar | Hueco | Observación | diseño, 8.3 | Los 0,69 € salen de una oferta sin fecha. | ¿Quién pide una oferta nueva? | Compras | 2025-05-07 | Se acepta | Calidad | 2025-06-17 |
| H-19 | R-32 | No se sabe cómo envejece lo que pide R-32 | Duda técnica | Corregir | diseño, 9.2 | Todas las medidas son de muestras nuevas. | ¿Hace falta medirlo después del ensayo de vida? | Calidad | 2025-03-27 | Se acepta | Electrónica | 2025-05-16 |
| H-21 | R-35 | La cantidad de «Pulsador» no coincide | Contradicción | Corregir | diseño, 10.1 | La lista de piezas lleva 3 y el diseño habla de 5. | ¿Se corrige la lista o el diseño? | Compras | 2026-11-10 | Se acepta | Compras | 2026-12-11 |

## Puntos abiertos

- Hallazgos abiertos: 8 de 21.
- Abiertos que bloquean: H-01.
- La columna «Dónde» remite a un documento de diseño que no está en `material`.

## Historial

| Versión | Fecha | Qué cambia | Propuesta |
| ------- | ----- | ---------- | --------- |
| 1       | 2026-12-17 | Primera versión, sacada de la hoja «Hallazgos» en el original |           |
