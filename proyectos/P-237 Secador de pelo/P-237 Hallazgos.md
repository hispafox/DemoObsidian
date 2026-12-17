---
tipo: documento
proyecto: "[[P-237 Secador de pelo]]"
departamento:
version: 1
original: "[[CLING-cartera-40-productos.xlsx]]"
---

Hallazgos sobre los requisitos de [[P-237 Requisitos]].

## Abiertos

| Hallazgo | Requisito | Frase | Tipo | Gravedad | Dónde | Qué se ve | Pregunta | Lo vio | Abierto |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| H-06 | R-08 | El manual redondea el dato de R-08 | Contradicción | Observación | diseño, 4.2 | El manual dice «unos 20 N» y el requisito, 20 N. | ¿Se pone el valor exacto en el manual? | Software | 2026-11-27 |
| H-07 | R-09 | El manual redondea el dato de R-09 | Contradicción | Observación | diseño, 5.3 | El manual dice «unos 60 °C» y el requisito, 60 °C. | ¿Se pone el valor exacto en el manual? | Compras | 2026-04-29 |
| H-11 | R-17 | El precio de «Casquillo de bronce» está sin confirmar | Hueco | Observación | diseño, 6.6 | Los 0,16 € salen de una oferta sin fecha. | ¿Quién pide una oferta nueva? | Electrónica | 2026-09-02 |
| H-21 | R-27 | El precio de «Varistor» está sin confirmar | Hueco | Observación | diseño, 8.2 | Los 0,07 € salen de una oferta sin fecha. | ¿Quién pide una oferta nueva? | Electrónica | 2026-09-01 |
| H-23 | R-30 | El precio de «Relé de 12 V» está sin confirmar | Hueco | Observación | diseño, 9.3 | Los 0,37 € salen de una oferta sin fecha. | ¿Quién pide una oferta nueva? | Software | 2026-02-22 |
| H-24 | R-32 | La cantidad de «Carcasa inferior» no coincide | Contradicción | Corregir | diseño, 9.6 | La lista de piezas lleva 1 y el diseño habla de 2. | ¿Se corrige la lista o el diseño? | Software | 2026-04-04 |

## Cerrados

| Hallazgo | Requisito | Frase | Tipo | Gravedad | Dónde | Qué se ve | Pregunta | Lo vio | Abierto | Decisión | Decide | Cerrado |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| H-01 | R-01 | Falta la tolerancia de «Placa de control» | Hueco | Corregir | diseño, 4.2 | El plano da la medida nominal y deja la tolerancia en blanco. | ¿Qué tolerancia admite el montaje? | Diseño mecánico | 2026-05-02 | Se cambia el diseño | Software | 2026-07-03 |
| H-02 | R-01 | El precio de «Muelle de retorno» está sin confirmar | Hueco | Observación | diseño, 4.2 | Los 0,12 € salen de una oferta sin fecha. | ¿Quién pide una oferta nueva? | Diseño mecánico | 2025-10-24 | Se acepta | Diseño mecánico | 2026-01-04 |
| H-03 | R-05 | Falta la tolerancia de «Soporte de chapa plegada» | Hueco | Corregir | diseño, 4.5 | El plano da la medida nominal y deja la tolerancia en blanco. | ¿Qué tolerancia admite el montaje? | Software | 2026-05-18 | Se cambia el requisito | Software | 2026-05-22 |
| H-04 | R-07 | El precio de «Fusible térmico» está sin confirmar | Hueco | Observación | diseño, 4.2 | Los 0,32 € salen de una oferta sin fecha. | ¿Quién pide una oferta nueva? | Diseño mecánico | 2026-05-08 | Se cambia el requisito | Electrónica | 2026-05-22 |
| H-05 | R-07 | El plano y R-07 no dicen lo mismo | Contradicción | Corregir | diseño, 4.2 | El requisito pide 9000 ciclos y el plano lleva 7200 ciclos. | ¿Cuál de los dos manda? | Software | 2026-05-20 | Se cambia el diseño | Diseño mecánico | 2026-07-12 |
| H-08 | R-11 | La cantidad de «Varistor» no coincide | Contradicción | Corregir | diseño, 5.2 | La lista de piezas lleva 1 y el diseño habla de 3. | ¿Se corrige la lista o el diseño? | Electrónica | 2026-03-21 | Se acepta | Compras | 2026-05-27 |
| H-09 | R-16 | Falta la tolerancia de «Tornillo M4 × 12» | Hueco | Corregir | diseño, 6.1 | El plano da la medida nominal y deja la tolerancia en blanco. | ¿Qué tolerancia admite el montaje? | Software | 2025-11-06 | Se cambia el diseño | Electrónica | 2025-11-16 |
| H-10 | R-16 | La cantidad de «Cable de red con clavija» no coincide | Contradicción | Corregir | diseño, 6.1 | La lista de piezas lleva 1 y el diseño habla de 2. | ¿Se corrige la lista o el diseño? | Compras | 2026-03-14 | Se cambia el diseño | Compras | 2026-05-19 |
| H-12 | R-21 | Falta la tolerancia de «Tornillo M3 × 8» | Hueco | Corregir | diseño, 7.3 | El plano da la medida nominal y deja la tolerancia en blanco. | ¿Qué tolerancia admite el montaje? | Compras | 2026-01-03 | Se acepta | Compras | 2026-02-11 |
| H-13 | R-21 | No se sabe cómo envejece lo que pide R-21 | Duda técnica | Corregir | diseño, 7.3 | Todas las medidas son de muestras nuevas. | ¿Hace falta medirlo después del ensayo de vida? | Calidad | 2026-04-13 | Se cambia el diseño | Calidad | 2026-06-15 |
| H-14 | R-22 | Falta la tolerancia de «Muelle de retorno» | Hueco | Corregir | diseño, 7.4 | El plano da la medida nominal y deja la tolerancia en blanco. | ¿Qué tolerancia admite el montaje? | Compras | 2026-05-15 | Se cambia el requisito | Diseño mecánico | 2026-06-16 |
| H-15 | R-22 | Falta la tolerancia de «Diodo rectificador» | Hueco | Corregir | diseño, 7.4 | El plano da la medida nominal y deja la tolerancia en blanco. | ¿Qué tolerancia admite el montaje? | Software | 2026-03-04 | Se cambia el requisito | Diseño mecánico | 2026-04-11 |
| H-16 | R-23 | «Eje de acero de 6 mm» depende de un solo proveedor | Duda técnica | Observación | diseño, 7.5 | Solo la sirve Juntas y Retenes Olivar, en 20 días. | ¿Se busca una segunda fuente? | Diseño mecánico | 2026-09-02 | Se cambia el diseño | Diseño mecánico | 2026-10-23 |
| H-17 | R-24 | El plano y R-24 no dicen lo mismo | Contradicción | Corregir | diseño, 7.6 | El requisito pide 1,5 °C y el plano lleva 1,88 °C. | ¿Cuál de los dos manda? | Software | 2025-10-21 | Se cambia el requisito | Software | 2025-11-29 |
| H-18 | R-24 | No se sabe cómo envejece lo que pide R-24 | Duda técnica | Corregir | diseño, 7.6 | Todas las medidas son de muestras nuevas. | ¿Hace falta medirlo después del ensayo de vida? | Software | 2026-09-14 | Se cambia el diseño | Electrónica | 2026-11-22 |
| H-19 | R-26 | El precio de «Carcasa superior» está sin confirmar | Hueco | Observación | diseño, 8.4 | Los 0,53 € salen de una oferta sin fecha. | ¿Quién pide una oferta nueva? | Software | 2026-08-12 | Se acepta | Software | 2026-09-04 |
| H-20 | R-27 | El plano y R-27 no dicen lo mismo | Contradicción | Corregir | diseño, 8.2 | El requisito pide 24 h y el plano lleva 26,4 h. | ¿Cuál de los dos manda? | Electrónica | 2026-11-15 | Se cambia el diseño | Diseño mecánico | 2026-11-23 |
| H-22 | R-28 | El plano y R-28 no dicen lo mismo | Contradicción | Corregir | diseño, 8.6 | El requisito pide 10 min y el plano lleva 12,5 min. | ¿Cuál de los dos manda? | Software | 2026-05-18 | Se cambia el requisito | Calidad | 2026-06-01 |
| H-25 | R-33 | El manual redondea el dato de R-33 | Contradicción | Observación | diseño, 10.5 | El manual dice «unos 5 %» y el requisito, 5 %. | ¿Se pone el valor exacto en el manual? | Calidad | 2026-02-12 | Se acepta | Software | 2026-03-14 |
| H-26 | R-33 | Falta la tolerancia de «Etiqueta de características» | Hueco | Corregir | diseño, 10.5 | El plano da la medida nominal y deja la tolerancia en blanco. | ¿Qué tolerancia admite el montaje? | Software | 2025-12-30 | Se acepta | Software | 2026-02-18 |
| H-27 | R-34 | «Diodo rectificador» depende de un solo proveedor | Duda técnica | Observación | diseño, 10.2 | Solo la sirve Conectores Brisamar, en 3 días. | ¿Se busca una segunda fuente? | Electrónica | 2026-05-03 | Se cambia el requisito | Electrónica | 2026-07-01 |

## Puntos abiertos

- Hallazgos abiertos: 6 de 27.
- La columna «Dónde» remite a un documento de diseño que no está en `material`.

## Historial

| Versión | Fecha | Qué cambia | Propuesta |
| ------- | ----- | ---------- | --------- |
| 1       | 2026-12-17 | Primera versión, sacada de la hoja «Hallazgos» en el original |           |
