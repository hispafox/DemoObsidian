---
tipo: documento
proyecto: "[[P-101 Tostadora de dos ranuras]]"
departamento:
version: 3
original: "[[CLING-escandallo.docx]]"
---

# Escandallo de piezas: tostadora eléctrica

Precios consultados el Dec 10, 2026

De las 25 referencias del diseño, seis tienen precio publicado localizado y suman 9,56 € más 1,31 £ por tostadora; el resto son piezas a medida o componentes menores todavía sin consultar. El coste real de un prototipo lo dominan las piezas a medida, no la electrónica.

Volumen de referencia: prototipo, de 1 a 10 unidades. Precios sin IVA ni portes.

## 1. Piezas con precio publicado

| Ref. | Pieza | Cant. | Proveedor y referencia | Precio unitario | Compra mínima |
| --- | --- | --- | --- | --- | --- |
| F1 | Fusible térmico 216 °C, 10 A, 250 V~ | 1 | [RS, Selco SWTC-421-3535](https://befr.rs-online.com/web/p/thermal-fuses/1117811) | 1,959 € | Paquete de 10: 19,59 € |
| K1 | Relé 12 V c.c., 1 contacto NA, 10 A | 1 | [RS, Omron G5LE-1A DC12](https://uk.rs-online.com/web/p/power-relays/6839163) | 1,31 £ | Paquete de 5: 6,55 £ |
| VR1 | Varistor 275 V~, disco de 14 mm | 1 | [Farnell, TDK/EPCOS B72214S0271K101](https://ie.farnell.com/epcos/b72214s0271k101/varistor-mov-710v-4-5ka-disc-14mm/dp/2309122) | 0,54 € | 1 unidad |
| U3 | Microcontrolador de 8 bits con ADC | 1 | [RS, Microchip ATTINY404-SSN](https://it.rs-online.com/web/p/microcontroller/1936227) | 0,518 € | Paquete de 25: 12,95 € |
| U1 | Regulador lineal de 12 V | 1 | [TME, STMicroelectronics L7812CV](https://www.tme.eu/ie/en/details/l7812cv/fixed-voltage-regulators/stmicroelectronics/) | 0,46 € | 1 unidad |
| X1 | Cable de red con clavija tipo F, H05VV-F, 1,5 m | 1 | [RS, Lapp ÖLFLEX PLUG 70261148](https://es.rs-online.com/web/p/cable-de-control/2804418) | 6,08 € | 1 unidad |

**Subtotal por tostadora:** 9,56 € + 1,31 £.

**Desembolso real respetando compras mínimas:** 39,62 € + 6,55 £, porque F1, K1 y U3 solo se venden en paquetes.

Tres salvedades sobre estas líneas:

- El cable X1 con precio es de 3 × 1,5 mm², la misma sección que pide el diseño. El precio es para prototipo, de 1 a 10 unidades.
- El ATtiny404 y el Omron G5LE son propuestas de pieza concretas para poder dar precio. El documento de diseño solo fija sus características.
- El relé K1 con precio tiene un contacto de 10 A, mayor que los 5 A del diseño.

## 2. Piezas a medida, a cotizar

Ninguna de estas piezas tiene precio público; se piden por oferta con plano. Las cifras de la columna de referencia no son el precio de la pieza, solo un orden de magnitud de productos parecidos.

| Ref. | Pieza | Cant. | Fabricantes posibles | Referencia de mercado |
| --- | --- | --- | --- | --- |
| R1, R2, R3 | Elementos calefactores de hilo sobre mica, R2 con toma | 3 | [IHP, resistencias de mica a medida](https://www.directindustry.com/prod/ihp/product-4623880-2875080.html); Zhongshan Yida Electric Heating | Una [resistencia de mica estándar de 400 W y 230 V cuesta 27,95 € en RS](https://ie.rs-online.com/web/p/heating-elements/9210035); no es un elemento de tostadora |
| L1 | Electroimán de retención de 12 V con pestillo | 1 | Sin proveedor localizado | Solo se encontraron recambios de tostadoras industriales de EE. UU., a 120 V, no equivalentes |
| S1 | Interruptor bipolar accionado por el pestillo | 1 | Sin proveedor localizado | Suele ir integrado en el conjunto de carro y pestillo |
| — | Chasis, carcasa, carro, muelle y bandeja recogemigas | 1 juego | Sin proveedor localizado | Fuera del alcance del diseño eléctrico |
| — | Placa de circuito impreso del control | 1 | Sin proveedor localizado | Depende del diseño de placa, aún no hecho |

## 3. Componentes menores sin precio consultado

Son piezas de catálogo de cualquier distribuidor (RS, Farnell, Mouser, DigiKey, TME), pero no se ha buscado su precio:

- U2, regulador de 5 V.
- D1, D2, D3, C1 y RF1.
- Q1 y Q2.
- RV1, S2, S3 y S4.
- BZ1 y H1.
- Cableado interno de alta temperatura y terminales.

## 4. Cómo leer estos precios

- Los precios se han tomado de los resultados de búsqueda de cada distribuidor, sin abrir la ficha de cada producto. Hay que confirmarlos en la web antes de pedir.
- Las tiendas consultadas son de distintos países (Bélgica, Reino Unido, Irlanda, Italia, España). El precio en la tienda española del mismo distribuidor puede variar.
- No se ha convertido la libra a euros para no introducir un tipo de cambio sin verificar.
- La temperatura de 216 °C de F1 es una elección provisional para poder dar precio; la definitiva sale del ensayo de calentamiento.

## Puntos abiertos

## Historial

| Versión | Fecha | Qué cambia | Propuesta |
| ------- | ----- | ---------- | --------- |
| 1       |       |            |           |
| 2       | 2026-12-17 | Se aclara que el relé K1 con precio tiene un contacto de 10 A y el diseño pide 5 A | [[P-101 Aclarar el contacto del relé K1 en el escandallo]] |
| 3       | 2026-12-17 | El cable X1 con precio ya coincide con la sección del diseño, 3 × 1,5 mm²; se mantiene el aviso de que el precio es para prototipo | [[P-101 Subir la sección del cable de red en el diseño]] |
