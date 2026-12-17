---
tipo: documento
proyecto: "[[P-209 Exprimidor eléctrico]]"
departamento:
version: 1
original: "[[CLING-cartera-40-productos.xlsx]]"
---

Requisitos del producto, por área. Los componentes son los de [[P-209 Componentes]]. Los ensayos están en [[P-209 Ensayos]].

## Mecánica

| Requisito | Qué tiene que cumplir | Límite | Unidad | Sentido | Origen | Sección | Componentes | Cobertura | Qué falta |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| R-01 | La masa total no pasa de 1,4 kg | 1,4 | kg | Como máximo | Cliente | 4.4 | C04, C21, C22 | Con ensayo |  |
| R-02 | El conjunto aguanta una caída de 800 mm sobre superficie dura | 800 | mm | Como mínimo | Cliente | 4.6 | C14, C29 | Con ensayo |  |
| R-03 | La carcasa soporta una fuerza de 250 N en el centro de la tapa | 250 | N | Como mínimo | Diseño | 4.3 | C08, C18, C25 | Con ensayo |  |
| R-04 | La flecha máxima del soporte es de 1,5 mm con la carga de uso | 1,5 | mm | Como máximo | Diseño | 4.6 | C07, C10, C16 | Con ensayo |  |
| R-05 | La holgura entre piezas móviles no pasa de 0,4 mm | 0,4 | mm | Como máximo | Fabricación | 4.3 | C17, C21, C28 | Con ensayo |  |
| R-06 | El par de apriete de los tornillos de cierre llega a 1,2 N·m | 1,2 | N·m | Como mínimo | Fabricación | 4.6 | C03 | Con ensayo |  |
| R-07 | El mecanismo aguanta 15000 ciclos de uso | 15000 | ciclos | Como mínimo | Cliente | 4.3 | C23, C24 | Parcial | Falta probarlo con la tensión un 10 % por encima |
| R-08 | La fuerza para accionar el mando no pasa de 20 N | 20 | N | Como máximo | Cliente | 4.1 | C01, C26 | Parcial | Falta probarlo con la tensión un 10 % por debajo |

## Térmica

| Requisito | Qué tiene que cumplir | Límite | Unidad | Sentido | Origen | Sección | Componentes | Cobertura | Qué falta |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| R-09 | Las zonas que se tocan no pasan de 60 °C | 60 | °C | Como máximo | Seguridad | 5.4 | C03, C30 | Con ensayo |  |
| R-10 | El equipo funciona a 40 °C de temperatura ambiente | 40 | °C | Como mínimo | Cliente | 5.2 | C12, C24, C30 | Con ensayo |  |
| R-11 | El interior de la caja de control no pasa de 75 °C | 75 | °C | Como máximo | Diseño | 5.4 | C18, C28 | Parcial | Falta probarlo con la tensión un 10 % por encima |
| R-12 | El equipo llega a régimen antes de 120 s | 120 | s | Como máximo | Cliente | 5.2 | C07, C13 | Con ensayo |  |

## Electrónica

| Requisito | Qué tiene que cumplir | Límite | Unidad | Sentido | Origen | Sección | Componentes | Cobertura | Qué falta |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| R-13 | El consumo no pasa de 85 W | 85 | W | Como máximo | Cliente | 6.6 | C17 | Con ensayo |  |
| R-14 | El consumo en reposo no pasa de 0,5 W | 0,5 | W | Como máximo | Cliente | 6.3 | C01, C18, C28 | Parcial | Falta hacerlo a la temperatura más alta |
| R-15 | La resistencia de aislamiento llega a 7 MΩ | 7 | MΩ | Como mínimo | Seguridad | 6.6 | C10, C13 | Con ensayo |  |
| R-16 | La continuidad de tierra no pasa de 0,1 Ω | 0,1 | Ω | Como máximo | Seguridad | 6.1 | C11, C25, C29 | Con ensayo |  |
| R-17 | La tensión de la alimentación de control se queda por encima de 4,75 V | 4,75 | V | Como mínimo | Diseño | 6.2 | C05 | Con ensayo |  |
| R-18 | El rizado de la alimentación no pasa de 50 mV | 50 | mV | Como máximo | Diseño | 6.4 | C15 | Con ensayo |  |
| R-19 | Las pistas de potencia no se calientan más de 20 °C sobre el ambiente | 20 | °C | Como máximo | Diseño | 6.6 | C24, C26 | Con ensayo |  |
| R-20 | El equipo arranca con la red al 90 % de su valor | 90 | % | Como máximo | Diseño | 6.1 | C18 | Con ensayo |  |

## Software

| Requisito | Qué tiene que cumplir | Límite | Unidad | Sentido | Origen | Sección | Componentes | Cobertura | Qué falta |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| R-21 | El equipo responde a una pulsación antes de 150 ms | 150 | ms | Como máximo | Cliente | 7.6 | C26 | Parcial | Falta probarlo con la tensión un 10 % por debajo |
| R-22 | Tras un bloqueo, el control se reinicia antes de 500 ms | 500 | ms | Como máximo | Seguridad | 7.1 | C06, C14, C20 | Con ensayo |  |
| R-23 | El registro guarda al menos 1000 eventos | 1000 | eventos | Como mínimo | Cliente | 7.5 | C03, C22, C25 | Parcial | Falta probarlo con la tensión un 10 % por encima |
| R-24 | El error de la medida de temperatura no pasa de 1,5 °C | 1,5 | °C | Como máximo | Cliente | 7.1 | C01, C15, C25 | Parcial | Falta probarlo con la tensión un 10 % por debajo |
| R-25 | Las pruebas automáticas cubren al menos el 80 % del código de control | 80 | % | Como mínimo | Calidad | 7.5 | C03, C13, C22 | Con ensayo |  |

## Ambiente

| Requisito | Qué tiene que cumplir | Límite | Unidad | Sentido | Origen | Sección | Componentes | Cobertura | Qué falta |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| R-26 | El ruido a un metro no pasa de 70 dB | 70 | dB | Como máximo | Cliente | 8.3 | C08, C12, C28 | Con ensayo |  |
| R-27 | Las piezas metálicas aguantan 24 h en cámara de niebla salina | 24 | h | Como mínimo | Cliente | 8.6 | C28 | Con ensayo |  |
| R-28 | El equipo aguanta 10 min de goteo vertical sin que entre agua | 10 | min | Como mínimo | Cliente | 8.6 | C08 | Con ensayo |  |
| R-29 | El equipo aguanta 30 min de vibración por eje | 30 | min | Como mínimo | Cliente | 8.5 | C04, C16 | Con ensayo |  |

## Fabricación

| Requisito | Qué tiene que cumplir | Límite | Unidad | Sentido | Origen | Sección | Componentes | Cobertura | Qué falta |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| R-30 | El montaje de una unidad no pasa de 12 min | 12 | min | Como máximo | Fabricación | 9.1 | C13, C30 | Con ensayo |  |
| R-31 | El coste de materiales no pasa de 13 € | 13 | € | Como máximo | Cliente | 9.1 | C12, C22, C29 | Con ensayo |  |
| R-32 | El número de referencias distintas de tornillo no pasa de 4 | 4 | ref. | Como máximo | Fabricación | 9.1 | C07, C13 | Con ensayo |  |

## Calidad

| Requisito | Qué tiene que cumplir | Límite | Unidad | Sentido | Origen | Sección | Componentes | Cobertura | Qué falta |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| R-33 | La repetibilidad de la medida principal no pasa del 5 % | 5 | % | Como máximo | Calidad | 10.1 | C06, C27, C29 | Con ensayo |  |
| R-34 | El marcado se lee después de 50 pasadas con un paño húmedo | 50 | pasadas | Como mínimo | Calidad | 10.5 | C14, C24, C26 | Con ensayo |  |
| R-35 | Cada unidad guarda su número de serie durante 10 años | 10 | años | Como mínimo | Calidad | 10.5 | C05, C13 | Con ensayo |  |

## Puntos abiertos

- La columna «Sección» remite a un documento de diseño que no está en `material`.

## Historial

| Versión | Fecha | Qué cambia | Propuesta |
| ------- | ----- | ---------- | --------- |
| 1       | 2026-12-17 | Primera versión, sacada de la hoja «Requisitos» en el original |           |
