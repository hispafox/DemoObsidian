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

Cambiar solo [[P-101 Escandallo#1. Piezas con precio publicado]]. El diseño no se toca.

Donde dice:

> Dos salvedades sobre estas líneas:

Pasa a decir:

> Tres salvedades sobre estas líneas:

Y al final de esa lista se añade:

> El relé K1 con precio tiene un contacto de 10 A, mayor que los 5 A del diseño.

Al aplicarlo, el escandallo pasa a la versión 2 y se anota en su Historial.

## Por qué

Los dos documentos dan valores distintos para el contacto de K1 y ninguno lo explica:

- 5 A, 250 V~: [[P-101 Diseño base#8.3 Dimensionado de componentes]] y [[P-101 Diseño base#9. Lista de componentes]].
- 10 A: [[P-101 Escandallo#1. Piezas con precio publicado]].

El escandallo dice que el Omron G5LE es una propuesta de pieza para poder dar precio y que el diseño fija las características. Por eso se aclara el escandallo, igual que ya hace con el cable X1.

La alternativa es subir el contacto a 10 A en las secciones 8.3 y 9 del diseño.

## Lo que ya hemos mirado

- El contacto trabaja a 1,96 A, y a 2,15 A con 253 V ([[P-101 Diseño base#8.3 Dimensionado de componentes]]). Los dos valores quedan por encima.
- La bobina es de 12 V en los dos documentos.
- El precio no cambia: la pieza es la misma.

## Lo que no hemos mirado

- La hoja de datos del Omron G5LE-1A DC12.
- Si hay un relé de 5 A con precio publicado.

## Revisión

Revisada por Claude el 2026-12-17.

**Recomendación: adelante.** El texto y los valores citados siguen en los documentos, y la frase nueva explica la diferencia sin cambiar el diseño ni el precio.

**Choca con:**

- Nada encontrado. Se ha buscado en los diez documentos de P-101, en sus dos imágenes y en las demás propuestas del proyecto.

**Habría que volver a mirar:**

- La tensión del contacto: el diseño pide 250 V~ y el escandallo solo da los 10 A. Se confirma en la hoja de datos del Omron G5LE-1A DC12 ([[P-101 Diseño base#9. Lista de componentes]], [[P-101 Escandallo#1. Piezas con precio publicado]]).
- Los 10 A: los precios se tomaron sin abrir la ficha de cada producto ([[P-101 Escandallo#4. Cómo leer estos precios]]).
- El consumo de la bobina: el control se estima en 0,15 A a 12 V, sin verificar, e incluye K1 ([[P-101 Diseño base#8.3 Dimensionado de componentes]]).

Las tres comprobaciones son sobre la pieza elegida y hacen falta antes de comprarla, no para aplicar esta aclaración.

## Decisión

Aprobada por Pedro Hernandez el 2026-12-17 y aplicada ese mismo día.

- Documento cambiado: [[P-101 Escandallo]], que pasa a la versión 2.
- Sitios añadidos al buscar: ninguno.
- Queda por comprobar, antes de comprar el relé, lo que recoge «Revisión» sobre su hoja de datos.
