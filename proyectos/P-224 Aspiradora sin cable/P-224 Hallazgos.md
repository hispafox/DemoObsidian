---
tipo: documento
proyecto: "[[P-224 Aspiradora sin cable]]"
departamento:
version: 1
original: "[[CLING-cartera-40-productos.xlsx]]"
---

Hallazgos sobre los requisitos de [[P-224 Requisitos]].

## Abiertos

| Hallazgo | Requisito | Frase | Tipo | Gravedad | Dónde | Qué se ve | Pregunta | Lo vio | Abierto |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| H-15 | R-15 | R-15 no dice en qué condiciones se mide | Hueco | Corregir | diseño, 6.2 | No consta la temperatura del laboratorio ni la tensión de alimentación. | ¿En qué condiciones se da por bueno? | Software | 2025-02-03 |
| H-16 | R-15 | El plano y R-15 no dicen lo mismo | Contradicción | Corregir | diseño, 6.2 | El requisito pide 7 MΩ y el plano lleva 5,6 MΩ. | ¿Cuál de los dos manda? | Diseño mecánico | 2026-05-20 |
| H-20 | R-21 | Falta la tolerancia de «Diodo rectificador» | Hueco | Corregir | diseño, 7.1 | El plano da la medida nominal y deja la tolerancia en blanco. | ¿Qué tolerancia admite el montaje? | Software | 2025-02-27 |
| H-21 | R-24 | No se sabe cómo envejece lo que pide R-24 | Duda técnica | Corregir | diseño, 7.3 | Todas las medidas son de muestras nuevas. | ¿Hace falta medirlo después del ensayo de vida? | Calidad | 2026-09-06 |

## Cerrados

| Hallazgo | Requisito | Frase | Tipo | Gravedad | Dónde | Qué se ve | Pregunta | Lo vio | Abierto | Decisión | Decide | Cerrado |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| H-01 | R-01 | R-01 no dice en qué condiciones se mide | Hueco | Corregir | diseño, 4.2 | No consta la temperatura del laboratorio ni la tensión de alimentación. | ¿En qué condiciones se da por bueno? | Software | 2025-03-27 | Se acepta | Diseño mecánico | 2025-05-14 |
| H-02 | R-03 | R-03 no dice en qué condiciones se mide | Hueco | Corregir | diseño, 4.6 | No consta la temperatura del laboratorio ni la tensión de alimentación. | ¿En qué condiciones se da por bueno? | Calidad | 2025-06-14 | Se cambia el requisito | Electrónica | 2025-08-06 |
| H-03 | R-03 | La cantidad de «Muelle de retorno» no coincide | Contradicción | Corregir | diseño, 4.6 | La lista de piezas lleva 2 y el diseño habla de 4. | ¿Se corrige la lista o el diseño? | Electrónica | 2024-12-18 | Se cambia el requisito | Electrónica | 2025-02-26 |
| H-04 | R-04 | No se sabe cómo envejece lo que pide R-04 | Duda técnica | Corregir | diseño, 4.1 | Todas las medidas son de muestras nuevas. | ¿Hace falta medirlo después del ensayo de vida? | Calidad | 2025-05-04 | Se cambia el requisito | Electrónica | 2025-06-23 |
| H-05 | R-04 | El manual redondea el dato de R-04 | Contradicción | Observación | diseño, 4.1 | El manual dice «unos 2 mm» y el requisito, 1,5 mm. | ¿Se pone el valor exacto en el manual? | Software | 2026-06-25 | Se acepta | Diseño mecánico | 2026-07-05 |
| H-06 | R-07 | No se sabe cómo envejece lo que pide R-07 | Duda técnica | Corregir | diseño, 4.3 | Todas las medidas son de muestras nuevas. | ¿Hace falta medirlo después del ensayo de vida? | Software | 2026-05-27 | Se acepta | Compras | 2026-07-25 |
| H-07 | R-07 | Falta la tolerancia de «Carcasa superior» | Hueco | Corregir | diseño, 4.3 | El plano da la medida nominal y deja la tolerancia en blanco. | ¿Qué tolerancia admite el montaje? | Calidad | 2026-07-13 | Se cambia el requisito | Electrónica | 2026-08-29 |
| H-08 | R-09 | Falta la tolerancia de «Microcontrolador de 8 bits» | Hueco | Corregir | diseño, 5.5 | El plano da la medida nominal y deja la tolerancia en blanco. | ¿Qué tolerancia admite el montaje? | Electrónica | 2025-09-10 | Se acepta | Compras | 2025-10-02 |
| H-09 | R-10 | R-10 cumple con un margen del 2,9 % | Duda técnica | Corregir | diseño, 5.3 | La medida es 41,16 °C y el límite, 40 °C. | ¿Basta ese margen con el producto envejecido? | Software | 2025-06-16 | Se cambia el diseño | Software | 2025-08-07 |
| H-10 | R-10 | Falta la tolerancia de «Etiqueta de características» | Hueco | Corregir | diseño, 5.3 | El plano da la medida nominal y deja la tolerancia en blanco. | ¿Qué tolerancia admite el montaje? | Diseño mecánico | 2025-04-24 | Se acepta | Calidad | 2025-06-25 |
| H-11 | R-11 | Falta la tolerancia de «Mazo de cables interno» | Hueco | Corregir | diseño, 5.5 | El plano da la medida nominal y deja la tolerancia en blanco. | ¿Qué tolerancia admite el montaje? | Calidad | 2026-04-17 | Se cambia el requisito | Software | 2026-05-12 |
| H-12 | R-11 | «Varistor» depende de un solo proveedor | Duda técnica | Observación | diseño, 5.5 | Solo la sirve Baterías Altamar, en 12 días. | ¿Se busca una segunda fuente? | Software | 2026-04-18 | Se cambia el diseño | Electrónica | 2026-05-28 |
| H-13 | R-12 | El precio de «Etiqueta de características» está sin confirmar | Hueco | Observación | diseño, 5.3 | Los 0,13 € salen de una oferta sin fecha. | ¿Quién pide una oferta nueva? | Calidad | 2025-02-17 | Se cambia el requisito | Diseño mecánico | 2025-04-27 |
| H-14 | R-12 | La cantidad de «Arandela dentada M4» no coincide | Contradicción | Corregir | diseño, 5.3 | La lista de piezas lleva 8 y el diseño habla de 9. | ¿Se corrige la lista o el diseño? | Compras | 2025-03-29 | Se cambia el diseño | Diseño mecánico | 2025-05-08 |
| H-17 | R-17 | R-17 cumple con un margen del 3,2 % | Duda técnica | Corregir | diseño, 6.2 | La medida es 4,9 V y el límite, 4,75 V. | ¿Basta ese margen con el producto envejecido? | Compras | 2025-02-09 | Se cambia el requisito | Software | 2025-04-14 |
| H-18 | R-18 | «Zumbador» depende de un solo proveedor | Duda técnica | Observación | diseño, 6.2 | Solo la sirve Pulsadores Trigal, en 5 días. | ¿Se busca una segunda fuente? | Calidad | 2026-10-31 | Se cambia el diseño | Electrónica | 2026-11-07 |
| H-19 | R-20 | La cantidad de «Etiqueta de características» no coincide | Contradicción | Corregir | diseño, 6.6 | La lista de piezas lleva 1 y el diseño habla de 2. | ¿Se corrige la lista o el diseño? | Diseño mecánico | 2025-08-10 | Se acepta | Software | 2025-10-09 |
| H-22 | R-24 | Falta la tolerancia de «Eje de acero de 6 mm» | Hueco | Corregir | diseño, 7.3 | El plano da la medida nominal y deja la tolerancia en blanco. | ¿Qué tolerancia admite el montaje? | Diseño mecánico | 2025-01-21 | Se cambia el requisito | Compras | 2025-01-29 |
| H-23 | R-25 | R-25 cumple con un margen del 5,8 % | Duda técnica | Corregir | diseño, 7.2 | La medida es 84,67 % y el límite, 80 %. | ¿Basta ese margen con el producto envejecido? | Diseño mecánico | 2025-08-05 | Se cambia el requisito | Software | 2025-09-13 |
| H-24 | R-26 | R-26 cumple con un margen del 3,2 % | Duda técnica | Corregir | diseño, 8.5 | La medida es 75,52 dB y el límite, 78 dB. | ¿Basta ese margen con el producto envejecido? | Calidad | 2026-10-04 | Se cambia el requisito | Software | 2026-12-11 |
| H-25 | R-27 | La cantidad de «Cable de red con clavija» no coincide | Contradicción | Corregir | diseño, 8.6 | La lista de piezas lleva 1 y el diseño habla de 3. | ¿Se corrige la lista o el diseño? | Software | 2026-05-10 | Se cambia el diseño | Electrónica | 2026-07-09 |
| H-26 | R-28 | El plano y R-28 no dicen lo mismo | Contradicción | Corregir | diseño, 8.3 | El requisito pide 10 min y el plano lleva 9 min. | ¿Cuál de los dos manda? | Calidad | 2026-03-02 | Se cambia el requisito | Calidad | 2026-03-15 |
| H-27 | R-31 | R-31 cumple con un margen del 3 % | Duda técnica | Corregir | diseño, 9.1 | La medida es 89,23 € y el límite, 92 €. | ¿Basta ese margen con el producto envejecido? | Diseño mecánico | 2025-12-15 | Se cambia el requisito | Calidad | 2026-01-06 |
| H-28 | R-32 | El precio de «Condensador electrolítico» está sin confirmar | Hueco | Observación | diseño, 9.2 | Los 0,35 € salen de una oferta sin fecha. | ¿Quién pide una oferta nueva? | Calidad | 2026-06-26 | Se cambia el diseño | Electrónica | 2026-07-17 |
| H-29 | R-33 | La cantidad de «Fusible térmico» no coincide | Contradicción | Corregir | diseño, 10.6 | La lista de piezas lleva 1 y el diseño habla de 2. | ¿Se corrige la lista o el diseño? | Diseño mecánico | 2025-01-09 | Se cambia el diseño | Compras | 2025-03-02 |
| H-30 | R-34 | El precio de «Eje de acero de 6 mm» está sin confirmar | Hueco | Observación | diseño, 10.4 | Los 3,58 € salen de una oferta sin fecha. | ¿Quién pide una oferta nueva? | Calidad | 2025-11-17 | Se acepta | Diseño mecánico | 2026-01-13 |
| H-31 | R-35 | R-35 no dice en qué condiciones se mide | Hueco | Corregir | diseño, 10.1 | No consta la temperatura del laboratorio ni la tensión de alimentación. | ¿En qué condiciones se da por bueno? | Diseño mecánico | 2026-09-24 | Se cambia el requisito | Software | 2026-11-05 |

## Puntos abiertos

- Hallazgos abiertos: 4 de 31.
- La columna «Dónde» remite a un documento de diseño que no está en `material`.

## Historial

| Versión | Fecha | Qué cambia | Propuesta |
| ------- | ----- | ---------- | --------- |
| 1       | 2026-12-17 | Primera versión, sacada de la hoja «Hallazgos» en el original |           |
