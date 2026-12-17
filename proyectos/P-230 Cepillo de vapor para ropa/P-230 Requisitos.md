---
tipo: documento
proyecto: "[[P-230 Cepillo de vapor para ropa]]"
departamento:
version: 1
original: "[[CLING-cartera-40-productos.xlsx]]"
---

Requisitos del producto, por área. Los componentes son los de [[P-230 Componentes]]. Los ensayos están en [[P-230 Ensayos]].

## Mecánica

| Requisito | Qué tiene que cumplir | Límite | Unidad | Sentido | Origen | Sección | Componentes | Cobertura | Qué falta |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| R-01 | La masa total no pasa de 1,1 kg | 1,1 | kg | Como máximo | Cliente | 4.6 | C06, C29 | Parcial | Se ha hecho con una pieza provisional |
| R-02 | El conjunto aguanta una caída de 800 mm sobre superficie dura | 800 | mm | Como mínimo | Cliente | 4.4 | C01, C04, C25 | Con ensayo |  |
| R-03 | La carcasa soporta una fuerza de 250 N en el centro de la tapa | 250 | N | Como mínimo | Diseño | 4.1 | C09 | Sin ensayo |  |
| R-04 | La flecha máxima del soporte es de 1,5 mm con la carga de uso | 1,5 | mm | Como máximo | Diseño | 4.6 | C06, C07, C08 | Con ensayo |  |
| R-05 | La holgura entre piezas móviles no pasa de 0,4 mm | 0,4 | mm | Como máximo | Fabricación | 4.1 | C12 | Con ensayo |  |
| R-06 | El par de apriete de los tornillos de cierre llega a 1,2 N·m | 1,2 | N·m | Como mínimo | Fabricación | 4.3 | C17, C25 | Con ensayo |  |
| R-07 | El mecanismo aguanta 7000 ciclos de uso | 7000 | ciclos | Como mínimo | Cliente | 4.3 | C22 | Sin ensayo |  |
| R-08 | La fuerza para accionar el mando no pasa de 20 N | 20 | N | Como máximo | Cliente | 4.4 | C19, C22 | Con ensayo |  |

## Térmica

| Requisito | Qué tiene que cumplir | Límite | Unidad | Sentido | Origen | Sección | Componentes | Cobertura | Qué falta |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| R-09 | Las zonas que se tocan no pasan de 60 °C | 60 | °C | Como máximo | Seguridad | 5.4 | C18 | Parcial | Falta medirlo después del ensayo de vida |
| R-10 | El equipo funciona a 40 °C de temperatura ambiente | 40 | °C | Como mínimo | Cliente | 5.4 | C02 | Sin ensayo |  |
| R-11 | El interior de la caja de control no pasa de 75 °C | 75 | °C | Como máximo | Diseño | 5.5 | C06 | Parcial | Falta medirlo después del ensayo de vida |
| R-12 | El equipo llega a régimen antes de 120 s | 120 | s | Como máximo | Cliente | 5.6 | C09 | Con ensayo |  |

## Electrónica

| Requisito | Qué tiene que cumplir | Límite | Unidad | Sentido | Origen | Sección | Componentes | Cobertura | Qué falta |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| R-13 | El consumo no pasa de 1500 W | 1500 | W | Como máximo | Cliente | 6.1 | C13, C15, C25 | Parcial | Falta el informe del laboratorio |
| R-14 | El consumo en reposo no pasa de 0,5 W | 0,5 | W | Como máximo | Cliente | 6.3 | C05 | Sin ensayo |  |
| R-15 | La resistencia de aislamiento llega a 7 MΩ | 7 | MΩ | Como mínimo | Seguridad | 6.6 | C22, C26, C30 | Sin ensayo |  |
| R-16 | La continuidad de tierra no pasa de 0,1 Ω | 0,1 | Ω | Como máximo | Seguridad | 6.6 | C11, C13, C16 | Con ensayo |  |
| R-17 | La tensión de la alimentación de control se queda por encima de 4,75 V | 4,75 | V | Como mínimo | Diseño | 6.5 | C19, C23, C24 | Con ensayo |  |
| R-18 | El rizado de la alimentación no pasa de 50 mV | 50 | mV | Como máximo | Diseño | 6.6 | C01, C03, C06 | Sin ensayo |  |
| R-19 | Las pistas de potencia no se calientan más de 20 °C sobre el ambiente | 20 | °C | Como máximo | Diseño | 6.2 | C06, C07, C18 | Con ensayo |  |
| R-20 | El equipo arranca con la red al 90 % de su valor | 90 | % | Como máximo | Diseño | 6.6 | C10, C25 | Sin ensayo |  |

## Software

| Requisito | Qué tiene que cumplir | Límite | Unidad | Sentido | Origen | Sección | Componentes | Cobertura | Qué falta |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| R-21 | El equipo responde a una pulsación antes de 150 ms | 150 | ms | Como máximo | Cliente | 7.4 | C07 | Parcial | Falta hacerlo a la temperatura más alta |
| R-22 | Tras un bloqueo, el control se reinicia antes de 500 ms | 500 | ms | Como máximo | Seguridad | 7.3 | C28 | Con ensayo |  |
| R-23 | El registro guarda al menos 1000 eventos | 1000 | eventos | Como mínimo | Cliente | 7.4 | C01 | Con ensayo |  |
| R-24 | El error de la medida de temperatura no pasa de 1,5 °C | 1,5 | °C | Como máximo | Cliente | 7.5 | C10, C29 | Parcial | Falta hacerlo a la temperatura más alta |
| R-25 | Las pruebas automáticas cubren al menos el 80 % del código de control | 80 | % | Como mínimo | Calidad | 7.4 | C08, C12 | Parcial | Falta repetirlo con tres muestras más |

## Ambiente

| Requisito | Qué tiene que cumplir | Límite | Unidad | Sentido | Origen | Sección | Componentes | Cobertura | Qué falta |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| R-26 | El ruido a un metro no pasa de 60 dB | 60 | dB | Como máximo | Cliente | 8.3 | C16, C24 | Con ensayo |  |
| R-27 | Las piezas metálicas aguantan 24 h en cámara de niebla salina | 24 | h | Como mínimo | Cliente | 8.6 | C07, C20 | Sin ensayo |  |
| R-28 | El equipo aguanta 10 min de goteo vertical sin que entre agua | 10 | min | Como mínimo | Cliente | 8.1 | C04 | Parcial | Falta el informe del laboratorio |
| R-29 | El equipo aguanta 30 min de vibración por eje | 30 | min | Como mínimo | Cliente | 8.3 | C04 | Con ensayo |  |

## Fabricación

| Requisito | Qué tiene que cumplir | Límite | Unidad | Sentido | Origen | Sección | Componentes | Cobertura | Qué falta |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| R-30 | El montaje de una unidad no pasa de 12 min | 12 | min | Como máximo | Fabricación | 9.6 | C30 | Sin ensayo |  |
| R-31 | El coste de materiales no pasa de 18 € | 18 | € | Como máximo | Cliente | 9.6 | C26 | Con ensayo |  |
| R-32 | El número de referencias distintas de tornillo no pasa de 4 | 4 | ref. | Como máximo | Fabricación | 9.1 | C29 | Con ensayo |  |

## Calidad

| Requisito | Qué tiene que cumplir | Límite | Unidad | Sentido | Origen | Sección | Componentes | Cobertura | Qué falta |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| R-33 | La repetibilidad de la medida principal no pasa del 5 % | 5 | % | Como máximo | Calidad | 10.6 | C30 | Con ensayo |  |
| R-34 | El marcado se lee después de 50 pasadas con un paño húmedo | 50 | pasadas | Como mínimo | Calidad | 10.2 | C10, C15 | Con ensayo |  |
| R-35 | Cada unidad guarda su número de serie durante 10 años | 10 | años | Como mínimo | Calidad | 10.5 | C07, C23 | Con ensayo |  |

## Puntos abiertos

- Requisitos sin ningún ensayo: R-03, R-07, R-10, R-14, R-15, R-18, R-20, R-27, R-30.
- La columna «Sección» remite a un documento de diseño que no está en `material`.

## Historial

| Versión | Fecha | Qué cambia | Propuesta |
| ------- | ----- | ---------- | --------- |
| 1       | 2026-12-17 | Primera versión, sacada de la hoja «Requisitos» en el original |           |
