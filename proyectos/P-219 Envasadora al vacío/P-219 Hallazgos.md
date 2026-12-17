---
tipo: documento
proyecto: "[[P-219 Envasadora al vacío]]"
departamento:
version: 1
original: "[[CLING-cartera-40-productos.xlsx]]"
---

Hallazgos sobre los requisitos de [[P-219 Requisitos]].

## Abiertos

| Hallazgo | Requisito | Frase | Tipo | Gravedad | Dónde | Qué se ve | Pregunta | Lo vio | Abierto |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| H-02 | R-04 | La cantidad de «Pulsador» no coincide | Contradicción | Corregir | diseño, 4.2 | La lista de piezas lleva 3 y el diseño habla de 5. | ¿Se corrige la lista o el diseño? | Compras | 2026-12-06 |
| H-05 | R-08 | El manual redondea el dato de R-08 | Contradicción | Observación | diseño, 4.5 | El manual dice «unos 20 N» y el requisito, 20 N. | ¿Se pone el valor exacto en el manual? | Compras | 2026-06-28 |
| H-06 | R-09 | Falta la tolerancia de «Arandela dentada M4» | Hueco | Corregir | diseño, 5.6 | El plano da la medida nominal y deja la tolerancia en blanco. | ¿Qué tolerancia admite el montaje? | Electrónica | 2026-05-21 |
| H-08 | R-15 | El plano y R-15 no dicen lo mismo | Contradicción | Corregir | diseño, 6.6 | El requisito pide 7 MΩ y el plano lleva 8,4 MΩ. | ¿Cuál de los dos manda? | Software | 2026-10-22 |
| H-13 | R-33 | El plano y R-33 no dicen lo mismo | Contradicción | Corregir | diseño, 10.4 | El requisito pide 5 % y el plano lleva 6,25 %. | ¿Cuál de los dos manda? | Electrónica | 2026-04-09 |
| H-14 | R-33 | Falta la tolerancia de «Carcasa superior» | Hueco | Corregir | diseño, 10.4 | El plano da la medida nominal y deja la tolerancia en blanco. | ¿Qué tolerancia admite el montaje? | Calidad | 2026-03-30 |
| H-15 | R-34 | «Caja de cartón» depende de un solo proveedor | Duda técnica | Observación | diseño, 10.5 | Solo la sirve Etiquetas Montelar, en 15 días. | ¿Se busca una segunda fuente? | Diseño mecánico | 2026-08-15 |

## Cerrados

| Hallazgo | Requisito | Frase | Tipo | Gravedad | Dónde | Qué se ve | Pregunta | Lo vio | Abierto | Decisión | Decide | Cerrado |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| H-01 | R-02 | El plano y R-02 no dicen lo mismo | Contradicción | Corregir | diseño, 4.1 | El requisito pide 800 mm y el plano lleva 720 mm. | ¿Cuál de los dos manda? | Electrónica | 2026-08-28 | Se cambia el diseño | Calidad | 2026-09-19 |
| H-03 | R-06 | El plano y R-06 no dicen lo mismo | Contradicción | Corregir | diseño, 4.4 | El requisito pide 1,2 N·m y el plano lleva 1,5 N·m. | ¿Cuál de los dos manda? | Diseño mecánico | 2026-06-01 | Se cambia el diseño | Compras | 2026-06-26 |
| H-04 | R-07 | R-07 cumple con un margen del 4,3 % | Duda técnica | Corregir | diseño, 4.1 | La medida es 12521 ciclos y el límite, 12000 ciclos. | ¿Basta ese margen con el producto envejecido? | Electrónica | 2026-06-04 | Se cambia el requisito | Compras | 2026-06-12 |
| H-07 | R-13 | «Conector de cuatro vías» depende de un solo proveedor | Duda técnica | Observación | diseño, 6.3 | Solo la sirve Sensores Altozano, en 45 días. | ¿Se busca una segunda fuente? | Electrónica | 2026-03-30 | Se cambia el requisito | Calidad | 2026-05-02 |
| H-09 | R-20 | Falta la tolerancia de «Carcasa inferior» | Hueco | Corregir | diseño, 6.4 | El plano da la medida nominal y deja la tolerancia en blanco. | ¿Qué tolerancia admite el montaje? | Software | 2026-11-29 | Se cambia el requisito | Diseño mecánico | 2026-12-11 |
| H-10 | R-22 | El precio de «Sensor de temperatura» está sin confirmar | Hueco | Observación | diseño, 7.6 | Los 0,73 € salen de una oferta sin fecha. | ¿Quién pide una oferta nueva? | Calidad | 2026-11-29 | Se acepta | Electrónica | 2026-12-11 |
| H-11 | R-24 | «Conector de cuatro vías» depende de un solo proveedor | Duda técnica | Observación | diseño, 7.4 | Solo la sirve Sensores Altozano, en 45 días. | ¿Se busca una segunda fuente? | Calidad | 2026-09-04 | Se cambia el requisito | Electrónica | 2026-09-22 |
| H-12 | R-25 | Falta la tolerancia de «Varistor» | Hueco | Corregir | diseño, 7.4 | El plano da la medida nominal y deja la tolerancia en blanco. | ¿Qué tolerancia admite el montaje? | Software | 2026-09-21 | Se cambia el requisito | Electrónica | 2026-11-22 |

## Puntos abiertos

- Hallazgos abiertos: 7 de 15.
- La columna «Dónde» remite a un documento de diseño que no está en `material`.

## Historial

| Versión | Fecha | Qué cambia | Propuesta |
| ------- | ----- | ---------- | --------- |
| 1       | 2026-12-17 | Primera versión, sacada de la hoja «Hallazgos» en el original |           |
