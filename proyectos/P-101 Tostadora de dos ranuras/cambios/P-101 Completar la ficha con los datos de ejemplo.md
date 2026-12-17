---
tipo: propuesta de cambio
proyecto: "[[P-101 Tostadora de dos ranuras]]"
propone: Claude
fecha: 2026-12-17
estado: aplicada
decide: Pedro Hernandez
fecha_decision: 2026-12-17
---

## Qué proponemos

Cambiar solo la ficha, [[P-101 Tostadora de dos ranuras]]. El diseño y el escandallo no se tocan.

En las propiedades, rellenar las tres que están vacías:

> inicio: 2026-06-05
> entrega: 2027-05-15
> coste_objetivo: 18

Al final de «Documentos», añadir:

> - [[P-101 Requisitos]]
> - [[P-101 Ensayos]]
> - [[P-101 Componentes]]
> - [[P-101 Hallazgos]]
> - [[P-101 Registro de cambios]]
> - [[P-101 No conformidades]]
> - [[P-101 Entregas]]
> - Original de estos siete: [[CLING-datos-ejemplo.xlsx]]

Al final de «Quién depende de quién», añadir:

> - [[P-101 Ensayos]] y [[P-101 Hallazgos]] dependen de [[P-101 Requisitos]]: cada fila cita un requisito.
> - [[P-101 Registro de cambios]] depende de [[P-101 Componentes]] y de [[P-101 Requisitos]]: cada cambio cita una pieza y un requisito.
> - [[P-101 No conformidades]] depende de [[P-101 Componentes]]: cada una cita una pieza.
> - [[P-101 Componentes]] y [[P-101 Escandallo]] dan precios distintos para seis piezas: [[P-101 Componentes#Puntos abiertos]].

## Por qué

[[CLING-datos-ejemplo.xlsx]] trae datos de P-101 que la ficha no tenía. Los siete documentos nuevos ya están en la carpeta del proyecto, pero la ficha no los enlaza.

## Lo que ya hemos mirado

- La fase es «Diseño» en la ficha y en la hoja «Proyectos» del original.
- El consumo máximo de P-101-R13, 900 W ([[P-101 Requisitos#Electrónica]]), coincide con la potencia asignada ([[P-101 Diseño base#2.1 Datos eléctricos]]).
- Las piezas suman 19,08 €, por encima de los 18 € de coste objetivo ([[P-101 Componentes#Coste]]).

## Lo que no hemos mirado

- Qué precio vale en las seis piezas que tienen uno distinto en [[P-101 Componentes#Piezas]] y en [[P-101 Escandallo#1. Piezas con precio publicado]].
- El resto de los requisitos frente al diseño.

## Revisión

## Decisión

Aprobada por Pedro Hernandez el 2026-12-17 y aplicada a la ficha ese mismo día.
