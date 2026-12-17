---
tipo: documento
proyecto: "[[P-231 Ventilador de torre]]"
departamento:
version: 1
original: "[[CLING-cartera-40-productos.xlsx]]"
---

Hallazgos sobre los requisitos de [[P-231 Requisitos]].

## Abiertos

| Hallazgo | Requisito | Frase | Tipo | Gravedad | Dónde | Qué se ve | Pregunta | Lo vio | Abierto |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| H-07 | R-09 | «Relé de 12 V» depende de un solo proveedor | Duda técnica | Observación | diseño, 5.2 | Solo la sirve Transformadores Peñalara Baja, en 12 días. | ¿Se busca una segunda fuente? | Diseño mecánico | 2025-12-06 |
| H-22 | R-29 | La cantidad de «Caja de cartón» no coincide | Contradicción | Corregir | diseño, 8.6 | La lista de piezas lleva 1 y el diseño habla de 3. | ¿Se corrige la lista o el diseño? | Diseño mecánico | 2026-02-28 |
| H-24 | R-30 | R-30 no dice en qué condiciones se mide | Hueco | Corregir | diseño, 9.1 | No consta la temperatura del laboratorio ni la tensión de alimentación. | ¿En qué condiciones se da por bueno? | Diseño mecánico | 2026-04-17 |
| H-28 | R-34 | El manual redondea el dato de R-34 | Contradicción | Observación | diseño, 10.1 | El manual dice «unos 50 pasadas» y el requisito, 50 pasadas. | ¿Se pone el valor exacto en el manual? | Compras | 2026-06-05 |

## Cerrados

| Hallazgo | Requisito | Frase | Tipo | Gravedad | Dónde | Qué se ve | Pregunta | Lo vio | Abierto | Decisión | Decide | Cerrado |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| H-01 | R-02 | El manual redondea el dato de R-02 | Contradicción | Observación | diseño, 4.2 | El manual dice «unos 800 mm» y el requisito, 800 mm. | ¿Se pone el valor exacto en el manual? | Calidad | 2026-06-28 | Se acepta | Software | 2026-08-10 |
| H-02 | R-03 | El precio de «Eje de acero de 6 mm» está sin confirmar | Hueco | Observación | diseño, 4.2 | Los 1,03 € salen de una oferta sin fecha. | ¿Quién pide una oferta nueva? | Compras | 2026-09-15 | Se acepta | Diseño mecánico | 2026-09-20 |
| H-03 | R-04 | La cantidad de «Junta tórica» no coincide | Contradicción | Corregir | diseño, 4.5 | La lista de piezas lleva 2 y el diseño habla de 3. | ¿Se corrige la lista o el diseño? | Software | 2025-07-11 | Se cambia el diseño | Electrónica | 2025-08-02 |
| H-04 | R-07 | La cantidad de «Cable de red con clavija» no coincide | Contradicción | Corregir | diseño, 4.5 | La lista de piezas lleva 1 y el diseño habla de 3. | ¿Se corrige la lista o el diseño? | Electrónica | 2025-11-17 | Se cambia el diseño | Compras | 2025-12-17 |
| H-05 | R-08 | El manual redondea el dato de R-08 | Contradicción | Observación | diseño, 4.3 | El manual dice «unos 20 N» y el requisito, 20 N. | ¿Se pone el valor exacto en el manual? | Software | 2025-07-21 | Se acepta | Compras | 2025-09-21 |
| H-06 | R-09 | El manual redondea el dato de R-09 | Contradicción | Observación | diseño, 5.2 | El manual dice «unos 60 °C» y el requisito, 60 °C. | ¿Se pone el valor exacto en el manual? | Compras | 2025-12-09 | Se cambia el diseño | Diseño mecánico | 2026-01-27 |
| H-08 | R-14 | «Resistencia de 1 %» depende de un solo proveedor | Duda técnica | Observación | diseño, 6.5 | Solo la sirve Componentes Levadía, en 25 días. | ¿Se busca una segunda fuente? | Electrónica | 2025-08-29 | Se cambia el diseño | Diseño mecánico | 2025-10-21 |
| H-09 | R-14 | El precio de «Placa de control» está sin confirmar | Hueco | Observación | diseño, 6.5 | Los 2,87 € salen de una oferta sin fecha. | ¿Quién pide una oferta nueva? | Software | 2026-01-18 | Se cambia el requisito | Diseño mecánico | 2026-01-30 |
| H-10 | R-15 | R-15 no dice en qué condiciones se mide | Hueco | Corregir | diseño, 6.2 | No consta la temperatura del laboratorio ni la tensión de alimentación. | ¿En qué condiciones se da por bueno? | Software | 2026-12-02 | Se cambia el requisito | Diseño mecánico | 2026-12-11 |
| H-11 | R-16 | El precio de «Placa de control» está sin confirmar | Hueco | Observación | diseño, 6.2 | Los 2,87 € salen de una oferta sin fecha. | ¿Quién pide una oferta nueva? | Calidad | 2026-01-12 | Se acepta | Compras | 2026-03-14 |
| H-12 | R-16 | El manual redondea el dato de R-16 | Contradicción | Observación | diseño, 6.2 | El manual dice «unos 0 Ω» y el requisito, 0,1 Ω. | ¿Se pone el valor exacto en el manual? | Software | 2026-06-18 | Se cambia el diseño | Compras | 2026-08-12 |
| H-13 | R-18 | El precio de «Etiqueta de características» está sin confirmar | Hueco | Observación | diseño, 6.3 | Los 0,05 € salen de una oferta sin fecha. | ¿Quién pide una oferta nueva? | Diseño mecánico | 2025-11-21 | Se cambia el diseño | Electrónica | 2026-01-14 |
| H-14 | R-18 | Falta la tolerancia de «Pulsador» | Hueco | Corregir | diseño, 6.3 | El plano da la medida nominal y deja la tolerancia en blanco. | ¿Qué tolerancia admite el montaje? | Diseño mecánico | 2026-07-31 | Se cambia el requisito | Compras | 2026-09-22 |
| H-15 | R-20 | «Casquillo de bronce» depende de un solo proveedor | Duda técnica | Observación | diseño, 6.6 | Solo la sirve Mecanizados Albariza, en 12 días. | ¿Se busca una segunda fuente? | Calidad | 2025-12-05 | Se acepta | Software | 2026-02-01 |
| H-16 | R-20 | La cantidad de «Microcontrolador de 8 bits» no coincide | Contradicción | Corregir | diseño, 6.6 | La lista de piezas lleva 1 y el diseño habla de 3. | ¿Se corrige la lista o el diseño? | Software | 2026-01-14 | Se cambia el diseño | Electrónica | 2026-03-30 |
| H-17 | R-23 | El plano y R-23 no dicen lo mismo | Contradicción | Corregir | diseño, 7.5 | El requisito pide 1000 eventos y el plano lleva 1100 eventos. | ¿Cuál de los dos manda? | Electrónica | 2025-12-09 | Se cambia el diseño | Calidad | 2025-12-24 |
| H-18 | R-23 | Falta la tolerancia de «Placa de control» | Hueco | Corregir | diseño, 7.5 | El plano da la medida nominal y deja la tolerancia en blanco. | ¿Qué tolerancia admite el montaje? | Calidad | 2026-09-07 | Se cambia el requisito | Software | 2026-10-27 |
| H-19 | R-26 | Falta la tolerancia de «Regulador de 5 V» | Hueco | Corregir | diseño, 8.2 | El plano da la medida nominal y deja la tolerancia en blanco. | ¿Qué tolerancia admite el montaje? | Electrónica | 2026-08-21 | Se cambia el requisito | Software | 2026-10-15 |
| H-20 | R-27 | El plano y R-27 no dicen lo mismo | Contradicción | Corregir | diseño, 8.2 | El requisito pide 24 h y el plano lleva 21,6 h. | ¿Cuál de los dos manda? | Software | 2025-09-21 | Se cambia el requisito | Software | 2025-09-26 |
| H-21 | R-28 | No se sabe cómo envejece lo que pide R-28 | Duda técnica | Corregir | diseño, 8.1 | Todas las medidas son de muestras nuevas. | ¿Hace falta medirlo después del ensayo de vida? | Electrónica | 2026-06-26 | Se acepta | Software | 2026-07-21 |
| H-23 | R-30 | No se sabe cómo envejece lo que pide R-30 | Duda técnica | Corregir | diseño, 9.1 | Todas las medidas son de muestras nuevas. | ¿Hace falta medirlo después del ensayo de vida? | Compras | 2026-08-01 | Se cambia el diseño | Software | 2026-08-13 |
| H-25 | R-32 | No se sabe cómo envejece lo que pide R-32 | Duda técnica | Corregir | diseño, 9.3 | Todas las medidas son de muestras nuevas. | ¿Hace falta medirlo después del ensayo de vida? | Software | 2026-11-09 | Se cambia el diseño | Diseño mecánico | 2026-12-02 |
| H-26 | R-32 | El precio de «Diodo rectificador» está sin confirmar | Hueco | Observación | diseño, 9.3 | Los 0,04 € salen de una oferta sin fecha. | ¿Quién pide una oferta nueva? | Calidad | 2026-03-12 | Se acepta | Diseño mecánico | 2026-05-20 |
| H-27 | R-33 | No se sabe cómo envejece lo que pide R-33 | Duda técnica | Corregir | diseño, 10.6 | Todas las medidas son de muestras nuevas. | ¿Hace falta medirlo después del ensayo de vida? | Calidad | 2026-05-05 | Se acepta | Software | 2026-06-16 |
| H-29 | R-35 | No se sabe cómo envejece lo que pide R-35 | Duda técnica | Corregir | diseño, 10.2 | Todas las medidas son de muestras nuevas. | ¿Hace falta medirlo después del ensayo de vida? | Electrónica | 2026-12-10 | Se acepta | Diseño mecánico | 2026-12-11 |

## Puntos abiertos

- Hallazgos abiertos: 4 de 29.
- La columna «Dónde» remite a un documento de diseño que no está en `material`.

## Historial

| Versión | Fecha | Qué cambia | Propuesta |
| ------- | ----- | ---------- | --------- |
| 1       | 2026-12-17 | Primera versión, sacada de la hoja «Hallazgos» en el original |           |
