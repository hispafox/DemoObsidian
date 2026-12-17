---
tipo: propuesta de cambio
proyecto: "[[P-101 Tostadora de dos ranuras]]"
propone: Pedro (Compras)
fecha: 2026-12-17
estado: aplicada
decide: Marta Ruiz (Dirección)
fecha_decision: 2026-12-17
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

Revisada por Claude el 2026-12-17.

**Recomendación: falta un dato.** No se sabe cuánto cuesta para fabricar un cable de 3 × 1,5 mm², y el coste de materiales ya pasa del límite. Se pide a Conectores Brisamar, proveedor de P-101-C23, junto con la sección del cable que sirve hoy.

**Choca con:**

- El coste de materiales no puede pasar de 18 € (P-101-R31) y las piezas ya suman 19,08 €. Si el cable de 1,5 mm² cuesta más que los 1,80 € de P-101-C23, el exceso crece; con el de 6,08 € del escandallo serían 23,36 € ([[P-101 Requisitos#Fabricación]], [[P-101 Componentes#Coste]]).
- El escandallo dice que el cable de 1,5 mm² «sirve para prototipo», no que sea el del producto. La propuesta ajusta el diseño a la pieza que tenía precio ([[P-101 Escandallo#1. Piezas con precio publicado]]).
- El texto nuevo del escandallo quita el aviso «Sirve para prototipo», pero los 6,08 € siguen siendo un precio para 1 a 10 unidades. Si se aprueba, conviene conservar ese aviso ([[P-101 Escandallo]], «Volumen de referencia»).

**Habría que volver a mirar:**

- **Frena la aprobación:** el precio para fabricar del cable de 3 × 1,5 mm² y la sección de P-101-C23, que el documento no dice ([[P-101 Componentes#Piezas]]).
- **Frena la aprobación:** la sección mínima de la tabla de EN IEC 60335-1, sin verificar. Si admite 0,75 mm² para 4,30 A, la norma no obliga al cambio; si pide más, el cambio hace falta aunque cueste más ([[P-101 Diseño base#8.3 Dimensionado de componentes]]).
- **Puede esperar hasta los planos para prototipo (2026-12-29):** si el cable más grueso cabe en el pasacables, el antitracción y los terminales ([[P-101 Diseño base#7.4 Mecánicas y de uso]], [[P-101 Entregas#Hitos]]).
- **Puede esperar hasta el prototipo:** la masa. El límite es de 1,8 kg y las dos muestras pesadas dan 1,56 y 1,67 kg (E-0001 y E-0002); no consta qué cable llevaban. Queda pendiente E-0003 ([[P-101 Ensayos]], P-101-R01 en [[P-101 Requisitos#Mecánica]]).
- **Puede esperar hasta el informe de ensayos:** los ensayos de calentamiento y de conexión a red, que incluyen el cable, se hacen con la sección que se decida ([[P-101 Diseño base#10. Verificación y ensayos]]).

Los textos que la propuesta da como actuales siguen en los documentos. El valor de 0,75 mm² no aparece en ningún otro sitio de los diez documentos ni en las dos imágenes, y no hay otra propuesta sin aplicar que toque el cable. No se ha consultado la norma ni la ficha del cable.

## Decisión

Aprobada por Marta Ruiz (Dirección) el 2026-12-17 y aplicada ese mismo día, sin esperar a los dos datos que según «Revisión» frenaban la aprobación.

- Documentos cambiados: [[P-101 Diseño base]], que pasa a la versión 2, y [[P-101 Escandallo]], que pasa a la versión 3.
- Diferencia con lo propuesto: la salvedad del escandallo conserva el aviso de prototipo. Queda así: «El cable X1 con precio es de 3 × 1,5 mm², la misma sección que pide el diseño. El precio es para prototipo, de 1 a 10 unidades.»
- Sitios añadidos al buscar: ninguno.
- Queda por saber el precio para fabricar del cable de 3 × 1,5 mm² y la sección de P-101-C23, y por comprobar la sección mínima de la tabla de EN IEC 60335-1.
- Queda por comprobar, en los plazos que da «Revisión», si el cable cabe en el pasacables, el antitracción y los terminales, la masa total y los ensayos que incluyen el cable.
