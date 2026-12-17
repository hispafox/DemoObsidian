---
tipo: documento
proyecto: "[[P-210 Licuadora lenta]]"
departamento:
version: 1
original: "[[CLING-cartera-40-productos.xlsx]]"
---

Hallazgos sobre los requisitos de [[P-210 Requisitos]].

## Abiertos

| Hallazgo | Requisito | Frase | Tipo | Gravedad | Dónde | Qué se ve | Pregunta | Lo vio | Abierto |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| H-01 | R-04 | El manual redondea el dato de R-04 | Contradicción | Observación | diseño, 4.4 | El manual dice «unos 2 mm» y el requisito, 1,5 mm. | ¿Se pone el valor exacto en el manual? | Calidad | 2025-12-10 |
| H-03 | R-07 | Falta la tolerancia de «Varistor» | Hueco | Corregir | diseño, 4.1 | El plano da la medida nominal y deja la tolerancia en blanco. | ¿Qué tolerancia admite el montaje? | Software | 2025-12-06 |
| H-04 | R-09 | El manual redondea el dato de R-09 | Contradicción | Observación | diseño, 5.4 | El manual dice «unos 60 °C» y el requisito, 60 °C. | ¿Se pone el valor exacto en el manual? | Diseño mecánico | 2026-11-25 |
| H-05 | R-09 | La cantidad de «Fusible térmico» no coincide | Contradicción | Corregir | diseño, 5.4 | La lista de piezas lleva 1 y el diseño habla de 2. | ¿Se corrige la lista o el diseño? | Software | 2026-07-30 |
| H-07 | R-12 | Falta la tolerancia de «Etiqueta de características» | Hueco | Corregir | diseño, 5.6 | El plano da la medida nominal y deja la tolerancia en blanco. | ¿Qué tolerancia admite el montaje? | Software | 2026-03-27 |
| H-09 | R-15 | «Regulador de 5 V» depende de un solo proveedor | Duda técnica | Observación | diseño, 6.1 | Solo la sirve Pulsadores Trigal, en 5 días. | ¿Se busca una segunda fuente? | Diseño mecánico | 2026-02-15 |
| H-10 | R-16 | No se sabe cómo envejece lo que pide R-16 | Duda técnica | Bloquea | diseño, 6.6 | Todas las medidas son de muestras nuevas. | ¿Hace falta medirlo después del ensayo de vida? | Software | 2026-01-15 |
| H-11 | R-18 | Falta la tolerancia de «Placa de control» | Hueco | Corregir | diseño, 6.3 | El plano da la medida nominal y deja la tolerancia en blanco. | ¿Qué tolerancia admite el montaje? | Diseño mecánico | 2025-12-21 |
| H-13 | R-21 | Falta la tolerancia de «Pie de goma» | Hueco | Corregir | diseño, 7.6 | El plano da la medida nominal y deja la tolerancia en blanco. | ¿Qué tolerancia admite el montaje? | Electrónica | 2025-12-22 |
| H-14 | R-23 | El plano y R-23 no dicen lo mismo | Contradicción | Corregir | diseño, 7.1 | El requisito pide 1000 eventos y el plano lleva 1100 eventos. | ¿Cuál de los dos manda? | Calidad | 2026-05-07 |
| H-15 | R-27 | El plano y R-27 no dicen lo mismo | Contradicción | Corregir | diseño, 8.5 | El requisito pide 24 h y el plano lleva 26,4 h. | ¿Cuál de los dos manda? | Electrónica | 2026-08-24 |
| H-16 | R-27 | El manual redondea el dato de R-27 | Contradicción | Observación | diseño, 8.5 | El manual dice «unos 24 h» y el requisito, 24 h. | ¿Se pone el valor exacto en el manual? | Electrónica | 2026-10-06 |
| H-17 | R-31 | «Tornillo M4 × 12» depende de un solo proveedor | Duda técnica | Observación | diseño, 9.6 | Solo la sirve Mecanizados Albariza, en 12 días. | ¿Se busca una segunda fuente? | Software | 2026-06-05 |
| H-18 | R-31 | R-31 no cumple en la muestra M03 | Duda técnica | Bloquea | diseño, 9.6 | La medida es 69,53 € y el límite, 64 €. | ¿Ha fallado la muestra, el método o el diseño? | Compras | 2026-04-11 |
| H-19 | R-32 | No se sabe cómo envejece lo que pide R-32 | Duda técnica | Corregir | diseño, 9.2 | Todas las medidas son de muestras nuevas. | ¿Hace falta medirlo después del ensayo de vida? | Software | 2026-10-21 |
| H-21 | R-33 | R-33 no dice en qué condiciones se mide | Hueco | Corregir | diseño, 10.6 | No consta la temperatura del laboratorio ni la tensión de alimentación. | ¿En qué condiciones se da por bueno? | Software | 2026-06-20 |

## Cerrados

| Hallazgo | Requisito | Frase | Tipo | Gravedad | Dónde | Qué se ve | Pregunta | Lo vio | Abierto | Decisión | Decide | Cerrado |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| H-02 | R-05 | El precio de «Microcontrolador de 8 bits» está sin confirmar | Hueco | Observación | diseño, 4.1 | Los 1,32 € salen de una oferta sin fecha. | ¿Quién pide una oferta nueva? | Compras | 2026-10-19 | Se acepta | Calidad | 2026-11-05 |
| H-06 | R-12 | No se sabe cómo envejece lo que pide R-12 | Duda técnica | Corregir | diseño, 5.6 | Todas las medidas son de muestras nuevas. | ¿Hace falta medirlo después del ensayo de vida? | Compras | 2025-11-30 | Se cambia el requisito | Electrónica | 2026-01-18 |
| H-08 | R-13 | El plano y R-13 no dicen lo mismo | Contradicción | Corregir | diseño, 6.6 | El requisito pide 240 W y el plano lleva 288 W. | ¿Cuál de los dos manda? | Electrónica | 2026-10-03 | Se cambia el requisito | Compras | 2026-11-22 |
| H-12 | R-20 | R-20 no dice en qué condiciones se mide | Hueco | Corregir | diseño, 6.4 | No consta la temperatura del laboratorio ni la tensión de alimentación. | ¿En qué condiciones se da por bueno? | Electrónica | 2026-09-10 | Se acepta | Compras | 2026-11-10 |
| H-20 | R-32 | El plano y R-32 no dicen lo mismo | Contradicción | Corregir | diseño, 9.2 | El requisito pide 4 ref. y el plano lleva 5 ref.. | ¿Cuál de los dos manda? | Diseño mecánico | 2026-08-31 | Se cambia el requisito | Diseño mecánico | 2026-09-09 |
| H-22 | R-34 | La cantidad de «Fusible térmico» no coincide | Contradicción | Corregir | diseño, 10.2 | La lista de piezas lleva 1 y el diseño habla de 3. | ¿Se corrige la lista o el diseño? | Compras | 2026-05-19 | Se cambia el diseño | Calidad | 2026-07-25 |

## Puntos abiertos

- Hallazgos abiertos: 16 de 22.
- Abiertos que bloquean: H-10, H-18.
- La columna «Dónde» remite a un documento de diseño que no está en `material`.

## Historial

| Versión | Fecha | Qué cambia | Propuesta |
| ------- | ----- | ---------- | --------- |
| 1       | 2026-12-17 | Primera versión, sacada de la hoja «Hallazgos» en el original |           |
