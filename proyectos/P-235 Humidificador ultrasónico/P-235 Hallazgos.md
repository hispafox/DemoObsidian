---
tipo: documento
proyecto: "[[P-235 Humidificador ultrasónico]]"
departamento:
version: 1
original: "[[CLING-cartera-40-productos.xlsx]]"
---

Hallazgos sobre los requisitos de [[P-235 Requisitos]].

## Abiertos

| Hallazgo | Requisito | Frase | Tipo | Gravedad | Dónde | Qué se ve | Pregunta | Lo vio | Abierto |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| H-11 | R-14 | El plano y R-14 no dicen lo mismo | Contradicción | Corregir | diseño, 6.1 | El requisito pide 0,5 W y el plano lleva 0,6 W. | ¿Cuál de los dos manda? | Compras | 2026-08-29 |
| H-14 | R-23 | Falta la tolerancia de «Arandela dentada M4» | Hueco | Corregir | diseño, 7.2 | El plano da la medida nominal y deja la tolerancia en blanco. | ¿Qué tolerancia admite el montaje? | Software | 2026-10-18 |
| H-20 | R-32 | Falta la tolerancia de «Conector de cuatro vías» | Hueco | Corregir | diseño, 9.5 | El plano da la medida nominal y deja la tolerancia en blanco. | ¿Qué tolerancia admite el montaje? | Software | 2026-04-21 |

## Cerrados

| Hallazgo | Requisito | Frase | Tipo | Gravedad | Dónde | Qué se ve | Pregunta | Lo vio | Abierto | Decisión | Decide | Cerrado |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| H-01 | R-01 | «Fusible térmico» depende de un solo proveedor | Duda técnica | Observación | diseño, 4.6 | Solo la sirve Relés y Mandos Orvalle, en 60 días. | ¿Se busca una segunda fuente? | Software | 2026-07-07 | Se acepta | Electrónica | 2026-07-13 |
| H-02 | R-02 | No se sabe cómo envejece lo que pide R-02 | Duda técnica | Corregir | diseño, 4.4 | Todas las medidas son de muestras nuevas. | ¿Hace falta medirlo después del ensayo de vida? | Software | 2026-10-02 | Se acepta | Calidad | 2026-10-30 |
| H-03 | R-03 | Falta la tolerancia de «Resistencia de 1 %» | Hueco | Corregir | diseño, 4.4 | El plano da la medida nominal y deja la tolerancia en blanco. | ¿Qué tolerancia admite el montaje? | Software | 2026-06-09 | Se cambia el requisito | Electrónica | 2026-08-20 |
| H-04 | R-06 | El plano y R-06 no dicen lo mismo | Contradicción | Corregir | diseño, 4.1 | El requisito pide 1,2 N·m y el plano lleva 0,96 N·m. | ¿Cuál de los dos manda? | Diseño mecánico | 2026-05-26 | Se acepta | Software | 2026-06-14 |
| H-05 | R-06 | La cantidad de «Soporte de chapa plegada» no coincide | Contradicción | Corregir | diseño, 4.1 | La lista de piezas lleva 2 y el diseño habla de 4. | ¿Se corrige la lista o el diseño? | Calidad | 2026-10-13 | Se cambia el requisito | Compras | 2026-12-06 |
| H-06 | R-07 | Falta la tolerancia de «Conector de cuatro vías» | Hueco | Corregir | diseño, 4.2 | El plano da la medida nominal y deja la tolerancia en blanco. | ¿Qué tolerancia admite el montaje? | Compras | 2026-10-15 | Se cambia el requisito | Calidad | 2026-11-06 |
| H-07 | R-09 | El plano y R-09 no dicen lo mismo | Contradicción | Corregir | diseño, 5.5 | El requisito pide 60 °C y el plano lleva 75 °C. | ¿Cuál de los dos manda? | Electrónica | 2026-03-21 | Se acepta | Software | 2026-05-31 |
| H-08 | R-10 | Falta la tolerancia de «Carcasa superior» | Hueco | Corregir | diseño, 5.3 | El plano da la medida nominal y deja la tolerancia en blanco. | ¿Qué tolerancia admite el montaje? | Calidad | 2026-09-10 | Se cambia el requisito | Compras | 2026-11-23 |
| H-09 | R-11 | El plano y R-11 no dicen lo mismo | Contradicción | Corregir | diseño, 5.1 | El requisito pide 75 °C y el plano lleva 82,5 °C. | ¿Cuál de los dos manda? | Software | 2026-10-04 | Se cambia el diseño | Compras | 2026-12-05 |
| H-10 | R-13 | La cantidad de «LED indicador» no coincide | Contradicción | Corregir | diseño, 6.1 | La lista de piezas lleva 2 y el diseño habla de 3. | ¿Se corrige la lista o el diseño? | Electrónica | 2026-04-19 | Se cambia el requisito | Calidad | 2026-04-23 |
| H-12 | R-19 | Falta la tolerancia de «Muelle de retorno» | Hueco | Corregir | diseño, 6.3 | El plano da la medida nominal y deja la tolerancia en blanco. | ¿Qué tolerancia admite el montaje? | Diseño mecánico | 2026-05-26 | Se cambia el diseño | Diseño mecánico | 2026-06-06 |
| H-13 | R-22 | El manual redondea el dato de R-22 | Contradicción | Observación | diseño, 7.1 | El manual dice «unos 500 ms» y el requisito, 500 ms. | ¿Se pone el valor exacto en el manual? | Calidad | 2026-05-03 | Se cambia el diseño | Calidad | 2026-07-03 |
| H-15 | R-23 | El manual redondea el dato de R-23 | Contradicción | Observación | diseño, 7.2 | El manual dice «unos 1000 eventos» y el requisito, 1000 eventos. | ¿Se pone el valor exacto en el manual? | Electrónica | 2026-05-27 | Se cambia el diseño | Electrónica | 2026-06-03 |
| H-16 | R-25 | La cantidad de «Carcasa inferior» no coincide | Contradicción | Corregir | diseño, 7.4 | La lista de piezas lleva 1 y el diseño habla de 3. | ¿Se corrige la lista o el diseño? | Electrónica | 2026-06-20 | Se acepta | Compras | 2026-06-28 |
| H-17 | R-28 | R-28 cumple con un margen del 3,8 % | Duda técnica | Corregir | diseño, 8.5 | La medida es 10,38 min y el límite, 10 min. | ¿Basta ese margen con el producto envejecido? | Software | 2026-09-11 | Se cambia el requisito | Compras | 2026-11-11 |
| H-18 | R-29 | Falta la tolerancia de «Soporte de chapa plegada» | Hueco | Corregir | diseño, 8.4 | El plano da la medida nominal y deja la tolerancia en blanco. | ¿Qué tolerancia admite el montaje? | Software | 2026-03-14 | Se cambia el requisito | Diseño mecánico | 2026-04-20 |
| H-19 | R-30 | R-30 cumple con un margen del 2,6 % | Duda técnica | Corregir | diseño, 9.2 | La medida es 11,69 min y el límite, 12 min. | ¿Basta ese margen con el producto envejecido? | Calidad | 2026-07-07 | Se cambia el requisito | Compras | 2026-08-28 |
| H-21 | R-34 | El precio de «Etiqueta de características» está sin confirmar | Hueco | Observación | diseño, 10.6 | Los 0,04 € salen de una oferta sin fecha. | ¿Quién pide una oferta nueva? | Software | 2026-07-25 | Se cambia el diseño | Electrónica | 2026-08-30 |
| H-22 | R-34 | El precio de «Arandela dentada M4» está sin confirmar | Hueco | Observación | diseño, 10.6 | Los 0,01 € salen de una oferta sin fecha. | ¿Quién pide una oferta nueva? | Calidad | 2026-08-16 | Se cambia el diseño | Electrónica | 2026-10-19 |

## Puntos abiertos

- Hallazgos abiertos: 3 de 22.
- La columna «Dónde» remite a un documento de diseño que no está en `material`.

## Historial

| Versión | Fecha | Qué cambia | Propuesta |
| ------- | ----- | ---------- | --------- |
| 1       | 2026-12-17 | Primera versión, sacada de la hoja «Hallazgos» en el original |           |
