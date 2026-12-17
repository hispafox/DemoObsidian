---
tipo: documento
proyecto: "[[P-213 Plancha de asar]]"
departamento:
version: 1
original: "[[CLING-cartera-40-productos.xlsx]]"
---

Requisitos del producto, por área. Los componentes son los de [[P-213 Componentes]]. Los ensayos están en [[P-213 Ensayos]].

## Mecánica

| Requisito | Qué tiene que cumplir | Límite | Unidad | Sentido | Origen | Sección | Componentes | Cobertura | Qué falta |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| R-01 | La masa total no pasa de 3 kg | 3 | kg | Como máximo | Cliente | 4.5 | C13, C22, C30 | Con ensayo |  |
| R-02 | El conjunto aguanta una caída de 800 mm sobre superficie dura | 800 | mm | Como mínimo | Cliente | 4.1 | C22, C25 | Parcial | Se ha hecho con una pieza provisional |
| R-03 | La carcasa soporta una fuerza de 250 N en el centro de la tapa | 250 | N | Como mínimo | Diseño | 4.6 | C10, C17 | Con ensayo |  |
| R-04 | La flecha máxima del soporte es de 1,5 mm con la carga de uso | 1,5 | mm | Como máximo | Diseño | 4.4 | C07, C17, C22 | Parcial | Falta el informe del laboratorio |
| R-05 | La holgura entre piezas móviles no pasa de 0,4 mm | 0,4 | mm | Como máximo | Fabricación | 4.5 | C16 | Con ensayo |  |
| R-06 | El par de apriete de los tornillos de cierre llega a 1,2 N·m | 1,2 | N·m | Como mínimo | Fabricación | 4.4 | C22 | Sin ensayo |  |
| R-07 | El mecanismo aguanta 8000 ciclos de uso | 8000 | ciclos | Como mínimo | Cliente | 4.5 | C03, C15 | Parcial | Falta medirlo después del ensayo de vida |
| R-08 | La fuerza para accionar el mando no pasa de 20 N | 20 | N | Como máximo | Cliente | 4.5 | C03, C21, C30 | Parcial | Falta repetirlo con tres muestras más |

## Térmica

| Requisito | Qué tiene que cumplir | Límite | Unidad | Sentido | Origen | Sección | Componentes | Cobertura | Qué falta |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| R-09 | Las zonas que se tocan no pasan de 60 °C | 60 | °C | Como máximo | Seguridad | 5.4 | C01 | Sin ensayo |  |
| R-10 | El equipo funciona a 40 °C de temperatura ambiente | 40 | °C | Como mínimo | Cliente | 5.3 | C15, C24 | Con ensayo |  |
| R-11 | El interior de la caja de control no pasa de 75 °C | 75 | °C | Como máximo | Diseño | 5.4 | C03, C12 | Sin ensayo |  |
| R-12 | El equipo llega a régimen antes de 120 s | 120 | s | Como máximo | Cliente | 5.3 | C04, C18, C19 | Sin ensayo |  |

## Electrónica

| Requisito | Qué tiene que cumplir | Límite | Unidad | Sentido | Origen | Sección | Componentes | Cobertura | Qué falta |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| R-13 | El consumo no pasa de 2000 W | 2000 | W | Como máximo | Cliente | 6.5 | C01, C10, C29 | Con ensayo |  |
| R-14 | El consumo en reposo no pasa de 0,5 W | 0,5 | W | Como máximo | Cliente | 6.6 | C09 | Parcial | Solo se ha hecho en vacío |
| R-15 | La resistencia de aislamiento llega a 7 MΩ | 7 | MΩ | Como mínimo | Seguridad | 6.1 | C07, C17, C22 | Sin ensayo |  |
| R-16 | La continuidad de tierra no pasa de 0,1 Ω | 0,1 | Ω | Como máximo | Seguridad | 6.4 | C19 | Parcial | Solo se ha hecho en vacío |
| R-17 | La tensión de la alimentación de control se queda por encima de 4,75 V | 4,75 | V | Como mínimo | Diseño | 6.6 | C11 | Con ensayo |  |
| R-18 | El rizado de la alimentación no pasa de 50 mV | 50 | mV | Como máximo | Diseño | 6.6 | C25 | Sin ensayo |  |
| R-19 | Las pistas de potencia no se calientan más de 20 °C sobre el ambiente | 20 | °C | Como máximo | Diseño | 6.1 | C14 | Con ensayo |  |
| R-20 | El equipo arranca con la red al 90 % de su valor | 90 | % | Como máximo | Diseño | 6.4 | C02, C25, C27 | Con ensayo |  |

## Software

| Requisito | Qué tiene que cumplir | Límite | Unidad | Sentido | Origen | Sección | Componentes | Cobertura | Qué falta |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| R-21 | El equipo responde a una pulsación antes de 150 ms | 150 | ms | Como máximo | Cliente | 7.5 | C07, C10, C25 | Parcial | Falta hacerlo a la temperatura más alta |
| R-22 | Tras un bloqueo, el control se reinicia antes de 500 ms | 500 | ms | Como máximo | Seguridad | 7.3 | C10, C11, C26 | Parcial | Falta probarlo con la tensión un 10 % por encima |
| R-23 | El registro guarda al menos 1000 eventos | 1000 | eventos | Como mínimo | Cliente | 7.6 | C08 | Con ensayo |  |
| R-24 | El error de la medida de temperatura no pasa de 1,5 °C | 1,5 | °C | Como máximo | Cliente | 7.2 | C02 | Parcial | Falta hacerlo a la temperatura más alta |
| R-25 | Las pruebas automáticas cubren al menos el 80 % del código de control | 80 | % | Como mínimo | Calidad | 7.1 | C22 | Con ensayo |  |

## Ambiente

| Requisito | Qué tiene que cumplir | Límite | Unidad | Sentido | Origen | Sección | Componentes | Cobertura | Qué falta |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| R-26 | El ruido a un metro no pasa de 42 dB | 42 | dB | Como máximo | Cliente | 8.3 | C06 | Con ensayo |  |
| R-27 | Las piezas metálicas aguantan 24 h en cámara de niebla salina | 24 | h | Como mínimo | Cliente | 8.1 | C02, C18 | Con ensayo |  |
| R-28 | El equipo aguanta 10 min de goteo vertical sin que entre agua | 10 | min | Como mínimo | Cliente | 8.6 | C02 | Con ensayo |  |
| R-29 | El equipo aguanta 30 min de vibración por eje | 30 | min | Como mínimo | Cliente | 8.3 | C18, C21 | Sin ensayo |  |

## Fabricación

| Requisito | Qué tiene que cumplir | Límite | Unidad | Sentido | Origen | Sección | Componentes | Cobertura | Qué falta |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| R-30 | El montaje de una unidad no pasa de 12 min | 12 | min | Como máximo | Fabricación | 9.6 | C05, C07, C24 | Con ensayo |  |
| R-31 | El coste de materiales no pasa de 25 € | 25 | € | Como máximo | Cliente | 9.5 | C11 | Con ensayo |  |
| R-32 | El número de referencias distintas de tornillo no pasa de 4 | 4 | ref. | Como máximo | Fabricación | 9.4 | C09 | Sin ensayo |  |

## Calidad

| Requisito | Qué tiene que cumplir | Límite | Unidad | Sentido | Origen | Sección | Componentes | Cobertura | Qué falta |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| R-33 | La repetibilidad de la medida principal no pasa del 5 % | 5 | % | Como máximo | Calidad | 10.4 | C11, C14 | Con ensayo |  |
| R-34 | El marcado se lee después de 50 pasadas con un paño húmedo | 50 | pasadas | Como mínimo | Calidad | 10.2 | C09, C15 | Con ensayo |  |
| R-35 | Cada unidad guarda su número de serie durante 10 años | 10 | años | Como mínimo | Calidad | 10.1 | C08, C13, C23 | Sin ensayo |  |

## Puntos abiertos

- Requisitos sin ningún ensayo: R-06, R-09, R-11, R-12, R-15, R-18, R-29, R-32, R-35.
- La columna «Sección» remite a un documento de diseño que no está en `material`.

## Historial

| Versión | Fecha | Qué cambia | Propuesta |
| ------- | ----- | ---------- | --------- |
| 1       | 2026-12-17 | Primera versión, sacada de la hoja «Requisitos» en el original |           |
