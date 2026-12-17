---
tipo: documento
proyecto: "[[P-103 Batidora de vaso]]"
departamento:
version: 1
original: "[[CLING-datos-ejemplo.xlsx]]"
---

Requisitos del producto, por área. Los ensayos están en [[P-103 Ensayos]].

## Mecánica

| Requisito | Qué tiene que cumplir | Límite | Unidad | Sentido | Origen | Versión | Responsable |
| --- | --- | --- | --- | --- | --- | --- | --- |
| P-103-R01 | La masa total no pasa de 3,6 kg | 3,6 | kg | Como máximo | Cliente | B | Diseño mecánico |
| P-103-R02 | El conjunto aguanta una caída de 800 mm sobre superficie dura | 800 | mm | Como mínimo | Cliente | B | Diseño mecánico |
| P-103-R03 | La carcasa soporta una fuerza de 250 N en el centro de la tapa | 250 | N | Como mínimo | Diseño | B | Diseño mecánico |
| P-103-R04 | La flecha máxima del soporte es de 1,5 mm con la carga de uso | 1,5 | mm | Como máximo | Diseño | C | Diseño mecánico |
| P-103-R05 | La holgura entre piezas móviles no pasa de 0,4 mm | 0,4 | mm | Como máximo | Fabricación | A | Diseño mecánico |
| P-103-R06 | El par de apriete de los tornillos de cierre llega a 1,2 N·m | 1,2 | N·m | Como mínimo | Fabricación | A | Diseño mecánico |
| P-103-R07 | El mecanismo aguanta 15000 ciclos de uso | 15000 | ciclos | Como mínimo | Cliente | B | Diseño mecánico |
| P-103-R08 | La fuerza para accionar el mando no pasa de 20 N | 20 | N | Como máximo | Cliente | C | Diseño mecánico |

## Térmica

| Requisito | Qué tiene que cumplir | Límite | Unidad | Sentido | Origen | Versión | Responsable |
| --- | --- | --- | --- | --- | --- | --- | --- |
| P-103-R09 | Las zonas que se tocan no pasan de 60 °C | 60 | °C | Como máximo | Seguridad | A | Diseño mecánico |
| P-103-R10 | El equipo funciona a 40 °C de temperatura ambiente | 40 | °C | Como mínimo | Cliente | A | Diseño mecánico |
| P-103-R11 | El interior de la caja de control no pasa de 75 °C | 75 | °C | Como máximo | Diseño | B | Diseño mecánico |
| P-103-R12 | El equipo llega a régimen antes de 120 s | 120 | s | Como máximo | Cliente | C | Diseño mecánico |

## Electrónica

| Requisito | Qué tiene que cumplir | Límite | Unidad | Sentido | Origen | Versión | Responsable |
| --- | --- | --- | --- | --- | --- | --- | --- |
| P-103-R13 | El consumo no pasa de 1200 W | 1200 | W | Como máximo | Cliente | B | Electrónica |
| P-103-R14 | El consumo en reposo no pasa de 0,5 W | 0,5 | W | Como máximo | Cliente | C | Electrónica |
| P-103-R15 | La resistencia de aislamiento llega a 7 MΩ | 7 | MΩ | Como mínimo | Seguridad | B | Electrónica |
| P-103-R16 | La continuidad de tierra no pasa de 0,1 Ω | 0,1 | Ω | Como máximo | Seguridad | A | Electrónica |
| P-103-R17 | La tensión de la alimentación de control se queda por encima de 4,75 V | 4,75 | V | Como mínimo | Diseño | C | Electrónica |
| P-103-R18 | El rizado de la alimentación no pasa de 50 mV | 50 | mV | Como máximo | Diseño | B | Electrónica |
| P-103-R19 | Las pistas de potencia no se calientan más de 20 °C sobre el ambiente | 20 | °C | Como máximo | Diseño | A | Electrónica |
| P-103-R20 | El equipo arranca con la red al 90 % de su valor | 90 | % | Como máximo | Diseño | B | Electrónica |

## Software

| Requisito | Qué tiene que cumplir | Límite | Unidad | Sentido | Origen | Versión | Responsable |
| --- | --- | --- | --- | --- | --- | --- | --- |
| P-103-R21 | El equipo responde a una pulsación antes de 150 ms | 150 | ms | Como máximo | Cliente | A | Software |
| P-103-R22 | Tras un bloqueo, el control se reinicia antes de 500 ms | 500 | ms | Como máximo | Seguridad | A | Software |
| P-103-R23 | El registro guarda al menos 1000 eventos | 1000 | eventos | Como mínimo | Cliente | C | Software |
| P-103-R24 | El error de la medida de temperatura no pasa de 1,5 °C | 1,5 | °C | Como máximo | Cliente | C | Software |
| P-103-R25 | Las pruebas automáticas cubren al menos el 80 % del código de control | 80 | % | Como mínimo | Calidad | A | Software |

## Ambiente

| Requisito | Qué tiene que cumplir | Límite | Unidad | Sentido | Origen | Versión | Responsable |
| --- | --- | --- | --- | --- | --- | --- | --- |
| P-103-R26 | El ruido a un metro no pasa de 80 dB | 80 | dB | Como máximo | Cliente | A | Calidad |
| P-103-R27 | Las piezas metálicas aguantan 24 h en cámara de niebla salina | 24 | h | Como mínimo | Cliente | A | Calidad |
| P-103-R28 | El equipo aguanta 10 min de goteo vertical sin que entre agua | 10 | min | Como mínimo | Cliente | C | Calidad |
| P-103-R29 | El equipo aguanta 30 min de vibración por eje | 30 | min | Como mínimo | Cliente | B | Calidad |

## Fabricación

| Requisito | Qué tiene que cumplir | Límite | Unidad | Sentido | Origen | Versión | Responsable |
| --- | --- | --- | --- | --- | --- | --- | --- |
| P-103-R30 | El montaje de una unidad no pasa de 12 min | 12 | min | Como máximo | Fabricación | C | Compras |
| P-103-R31 | El coste de materiales no pasa de 38 € | 38 | € | Como máximo | Cliente | C | Compras |
| P-103-R32 | El número de referencias distintas de tornillo no pasa de 4 | 4 | ref. | Como máximo | Fabricación | A | Compras |

## Calidad

| Requisito | Qué tiene que cumplir | Límite | Unidad | Sentido | Origen | Versión | Responsable |
| --- | --- | --- | --- | --- | --- | --- | --- |
| P-103-R33 | La repetibilidad de la medida principal no pasa del 5 % | 5 | % | Como máximo | Calidad | A | Calidad |
| P-103-R34 | El marcado se lee después de 50 pasadas con un paño húmedo | 50 | pasadas | Como mínimo | Calidad | B | Calidad |
| P-103-R35 | Cada unidad guarda su número de serie durante 10 años | 10 | años | Como mínimo | Calidad | A | Calidad |

## Puntos abiertos

- Requisitos sin ningún ensayo: P-103-R02, P-103-R04, P-103-R08, P-103-R14, P-103-R19, P-103-R21, P-103-R26, P-103-R29, P-103-R33.

## Historial

| Versión | Fecha | Qué cambia | Propuesta |
| ------- | ----- | ---------- | --------- |
| 1       | 2026-12-17 | Primera versión, sacada de la hoja «Requisitos» en el original |           |
