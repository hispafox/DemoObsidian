---
tipo: documento
proyecto: "[[P-222 Campana extractora de 60 cm]]"
departamento:
version: 1
original: "[[CLING-cartera-40-productos.xlsx]]"
---

Hallazgos sobre los requisitos de [[P-222 Requisitos]].

## Abiertos

| Hallazgo | Requisito | Frase | Tipo | Gravedad | Dónde | Qué se ve | Pregunta | Lo vio | Abierto |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| H-01 | R-01 | La cantidad de «Condensador electrolítico» no coincide | Contradicción | Corregir | diseño, 4.1 | La lista de piezas lleva 4 y el diseño habla de 6. | ¿Se corrige la lista o el diseño? | Compras | 2026-09-23 |
| H-02 | R-08 | «Cable de red con clavija» depende de un solo proveedor | Duda técnica | Observación | diseño, 4.1 | Solo la sirve Placas Nordeste, en 20 días. | ¿Se busca una segunda fuente? | Compras | 2026-10-07 |
| H-05 | R-11 | «Arandela dentada M4» depende de un solo proveedor | Duda técnica | Observación | diseño, 5.2 | Solo la sirve Juntas y Retenes Olivar, en 20 días. | ¿Se busca una segunda fuente? | Electrónica | 2026-10-07 |
| H-07 | R-13 | «Cable de red con clavija» depende de un solo proveedor | Duda técnica | Observación | diseño, 6.6 | Solo la sirve Placas Nordeste, en 20 días. | ¿Se busca una segunda fuente? | Diseño mecánico | 2026-11-17 |
| H-09 | R-16 | El precio de «Fusible térmico» está sin confirmar | Hueco | Observación | diseño, 6.4 | Los 1,63 € salen de una oferta sin fecha. | ¿Quién pide una oferta nueva? | Compras | 2026-11-17 |
| H-10 | R-17 | El plano y R-17 no dicen lo mismo | Contradicción | Corregir | diseño, 6.5 | El requisito pide 4,75 V y el plano lleva 5,94 V. | ¿Cuál de los dos manda? | Compras | 2026-10-14 |
| H-12 | R-20 | R-20 no cumple en la muestra M01 | Duda técnica | Bloquea | diseño, 6.5 | La medida es 107,86 % y el límite, 90 %. | ¿Ha fallado la muestra, el método o el diseño? | Compras | 2026-10-18 |
| H-15 | R-28 | Falta la tolerancia de «Caja de cartón» | Hueco | Corregir | diseño, 8.4 | El plano da la medida nominal y deja la tolerancia en blanco. | ¿Qué tolerancia admite el montaje? | Electrónica | 2026-11-09 |
| H-16 | R-30 | El precio de «Soporte de chapa plegada» está sin confirmar | Hueco | Observación | diseño, 9.3 | Los 3,54 € salen de una oferta sin fecha. | ¿Quién pide una oferta nueva? | Diseño mecánico | 2026-11-07 |
| H-19 | R-33 | El precio de «Conector de cuatro vías» está sin confirmar | Hueco | Observación | diseño, 10.6 | Los 0,65 € salen de una oferta sin fecha. | ¿Quién pide una oferta nueva? | Calidad | 2026-10-22 |
| H-20 | R-35 | R-35 no dice en qué condiciones se mide | Hueco | Corregir | diseño, 10.1 | No consta la temperatura del laboratorio ni la tensión de alimentación. | ¿En qué condiciones se da por bueno? | Calidad | 2026-10-08 |

## Cerrados

| Hallazgo | Requisito | Frase | Tipo | Gravedad | Dónde | Qué se ve | Pregunta | Lo vio | Abierto | Decisión | Decide | Cerrado |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| H-03 | R-08 | El manual redondea el dato de R-08 | Contradicción | Observación | diseño, 4.1 | El manual dice «unos 20 N» y el requisito, 20 N. | ¿Se pone el valor exacto en el manual? | Software | 2026-11-10 | Se acepta | Diseño mecánico | 2026-12-11 |
| H-04 | R-10 | R-10 no cumple en la muestra M03 | Duda técnica | Bloquea | diseño, 5.3 | La medida es 39,22 °C y el límite, 40 °C. | ¿Ha fallado la muestra, el método o el diseño? | Software | 2026-10-09 | Se cambia el diseño | Electrónica | 2026-11-30 |
| H-06 | R-11 | La cantidad de «Muelle de retorno» no coincide | Contradicción | Corregir | diseño, 5.2 | La lista de piezas lleva 2 y el diseño habla de 4. | ¿Se corrige la lista o el diseño? | Electrónica | 2026-12-03 | Se acepta | Software | 2026-12-11 |
| H-08 | R-15 | El precio de «Resistencia de 1 %» está sin confirmar | Hueco | Observación | diseño, 6.6 | Los 0,02 € salen de una oferta sin fecha. | ¿Quién pide una oferta nueva? | Software | 2026-09-05 | Se cambia el diseño | Compras | 2026-09-07 |
| H-11 | R-18 | El precio de «Mazo de cables interno» está sin confirmar | Hueco | Observación | diseño, 6.3 | Los 2,73 € salen de una oferta sin fecha. | ¿Quién pide una oferta nueva? | Electrónica | 2026-09-14 | Se cambia el requisito | Electrónica | 2026-09-29 |
| H-13 | R-21 | «Etiqueta de características» depende de un solo proveedor | Duda técnica | Observación | diseño, 7.5 | Solo la sirve Imprenta Técnica Alameda, en 60 días. | ¿Se busca una segunda fuente? | Software | 2026-10-07 | Se cambia el diseño | Diseño mecánico | 2026-11-14 |
| H-14 | R-28 | R-28 cumple con un margen del 3,4 % | Duda técnica | Corregir | diseño, 8.4 | La medida es 10,34 min y el límite, 10 min. | ¿Basta ese margen con el producto envejecido? | Diseño mecánico | 2026-09-28 | Se acepta | Diseño mecánico | 2026-12-03 |
| H-17 | R-30 | Falta la tolerancia de «Zumbador» | Hueco | Corregir | diseño, 9.3 | El plano da la medida nominal y deja la tolerancia en blanco. | ¿Qué tolerancia admite el montaje? | Calidad | 2026-11-20 | Se cambia el diseño | Software | 2026-12-11 |
| H-18 | R-31 | El manual redondea el dato de R-31 | Contradicción | Observación | diseño, 9.5 | El manual dice «unos 66 €» y el requisito, 66 €. | ¿Se pone el valor exacto en el manual? | Diseño mecánico | 2026-10-26 | Se cambia el diseño | Calidad | 2026-10-29 |

## Puntos abiertos

- Hallazgos abiertos: 11 de 20.
- Abiertos que bloquean: H-12.
- La columna «Dónde» remite a un documento de diseño que no está en `material`.

## Historial

| Versión | Fecha | Qué cambia | Propuesta |
| ------- | ----- | ---------- | --------- |
| 1       | 2026-12-17 | Primera versión, sacada de la hoja «Hallazgos» en el original |           |
