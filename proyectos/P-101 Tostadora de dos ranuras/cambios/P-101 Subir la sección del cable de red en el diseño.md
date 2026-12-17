---
tipo: propuesta de cambio
proyecto: "[[P-101 Tostadora de dos ranuras]]"
propone: Pedro (Compras)
fecha: 2026-12-17
estado: propuesta
decide:
fecha_decision:
---

## Qué proponemos

Que el cable de red X1 pase de 3 × 0,75 mm² a 3 × 1,5 mm² en el diseño, y ajustar la nota del escandallo que explica la diferencia.

**1. [[P-101 Diseño base#8.3 Dimensionado de componentes]]**, fila «Cable de red», columna «Elección». Donde dice:

> 3 × 0,75 mm²; sección mínima según la tabla de EN IEC 60335-1 **[sin verificar]**

Pasa a decir:

> 3 × 1,5 mm²; sección mínima según la tabla de EN IEC 60335-1 **[sin verificar]**

**2. [[P-101 Diseño base#9. Lista de componentes]]**, fila X1, columna «Valor de diseño». Donde dice:

> 3 × 0,75 mm²

Pasa a decir:

> 3 × 1,5 mm²

**3. [[P-101 Escandallo#1. Piezas con precio publicado]]**, primera salvedad. Donde dice:

> El cable X1 con precio es de 3 × 1,5 mm², mayor que los 3 × 0,75 mm² del diseño. Sirve para prototipo; no se localizó precio publicado de uno de 0,75 mm² con extremo libre.

Pasa a decir:

> El cable X1 con precio es de 3 × 1,5 mm², la misma sección que pide el diseño.

Al aplicarlo, el diseño pasa a la versión 2 y el escandallo a la versión 3, y se anota en el Historial de cada uno.

## Por qué

Para que el cable del diseño coincida con el del escandallo.

La alternativa es dejar el diseño en 3 × 0,75 mm² y pedir oferta de un cable de esa sección. El escandallo ya explica la diferencia: el de 1,5 mm² «sirve para prototipo» y se puso porque no se localizó precio publicado de uno de 0,75 mm² con extremo libre ([[P-101 Escandallo#1. Piezas con precio publicado]]).

## Lo que ya hemos mirado

- El valor de 0,75 mm² solo aparece en los tres sitios de «Qué proponemos». Las dos imágenes del proyecto nombran X1 sin dar su sección.
- El cable se dimensiona para 4,30 A, la corriente a 253 V ([[P-101 Diseño base#8.2 Comportamiento con la tensión de red]]). La corriente no cambia con esta propuesta.
- El cable tiene dos precios: 6,08 € en [[P-101 Escandallo#1. Piezas con precio publicado]] y 1,80 € en [[P-101 Componentes#Piezas]] (P-101-C23), que no dice de qué sección es.
- Las piezas suman 19,08 € y el límite es de 18 € ([[P-101 Componentes#Puntos abiertos]], P-101-R31 en [[P-101 Requisitos#Fabricación]]). Si el cable pasara de 1,80 € a 6,08 €, sumarían 23,36 €.

## Lo que no hemos mirado

- De qué sección es el cable P-101-C23, y cuánto costaría el de 3 × 1,5 mm² para fabricar, no para prototipo.
- Cuánto costaría uno de 3 × 0,75 mm² pidiendo oferta.
- La sección mínima que pide la tabla de EN IEC 60335-1, que en el diseño sigue sin verificar.
- Si el cable más grueso cabe en el pasacables y el antitracción ([[P-101 Diseño base#7.4 Mecánicas y de uso]]) y en los terminales.
- Cuánto aumenta la masa total, que tiene un límite de 1,8 kg (P-101-R01 en [[P-101 Requisitos#Mecánica]]).

## Revisión

## Decisión
