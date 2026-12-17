---
name: consultar
description: Contesta preguntas sobre los proyectos del vault citando documento y sección, sin cambiar ningún documento. Úsala siempre que alguien pregunte un dato (un valor, un precio, una fecha, un estado, un proveedor), el porqué de algo o quién lo decidió, aunque no diga el código del proyecto ni mencione el vault.
allowed-tools: Read, Grep, Glob, ToolSearch, mcp__engram__mem_search, mcp__engram__mem_save
---

# Consultar

Responde con lo que dicen los documentos de `proyectos`. No escribe en el vault: ni corrige, ni crea propuestas, ni anota nada, aunque encuentre un error. Si lo encuentra, lo cuenta en la respuesta.

## Pasos

1. **Averiguar el proyecto.** Por el código, por el nombre de la carpeta en `proyectos` o por lo que ya se venga hablando. Si no se sabe cuál es, o encajan varios (hay dos tostadoras y varias cafeteras), lo primero es preguntar de qué proyecto se trata y esperar la respuesta, sin buscar antes el dato en todos. Solo se miran varios proyectos, o todos, cuando la pregunta lo pide («¿qué proyectos llevan…?»).
2. **Buscar en sus documentos.** La ficha, que se llama igual que la carpeta, dice qué documentos hay y cuál depende de cuál. Buscar también por la referencia (K1, P-101-R13, E-0076) y por otras formas de nombrar lo mismo. Leer la sección entera, no solo la línea encontrada, y los «Puntos abiertos» del documento.
3. **Mirar en `cambios`**, si el proyecto tiene esa carpeta, si alguna propuesta toca el dato, y en qué estado está. Solo una propuesta `aplicada` está ya en el documento; con cualquier otro estado, el dato que vale es el del documento.
4. **Comparar.** Buscar el dato en los demás documentos del proyecto aunque ya haya aparecido en uno. Si no coinciden, se dan los dos valores y de dónde sale cada uno, sin elegir.

### Si preguntan por qué o quién

- El porqué es el que esté escrito. Si el documento da el valor pero no el motivo, se dice así; no se deduce uno.
- Quién decidió un cambio está en `decide` y en la sección «Decisión» de la propuesta. Quien figura en `propone` no es quien decidió.
- Un departamento en «Responsable» o «Lo vio» no es quien decidió. Si no consta quién fue, se dice que no consta.
- El «Registro de cambios» de un proyecto viene del original y es distinto de las propuestas de `cambios`.

## Guardar la consulta

Antes de responder se guarda en Engram según la skill `memoria`: la pregunta y dónde está la respuesta, sin copiar el valor. Si solo se ha preguntado de qué proyecto se trata, aún no se guarda nada.

## Respuesta

En este orden:

1. **El dato**, en la primera frase y con su unidad.
2. **De dónde sale**: documento y sección, enlazados con `[[documento#sección]]`.
3. **Lo que convenga saber**, solo si lo hay: una propuesta que lo toca y su estado, un punto abierto, una marca de **[sin verificar]**. Si no hay nada, la respuesta acaba en el paso anterior.

Si dos documentos no coinciden, los dos valores van en el punto 1, cada uno con su origen.

Si el dato no está, la primera frase lo dice, y después se indica dónde se ha buscado.

Una cuenta hecha en el momento se enseña como cuenta: se dice que es un cálculo de ahora, con la operación, los valores y de dónde sale cada uno. No se presenta como un dato del documento.

## Ejemplo

Pregunta: ¿de cuántos amperios es el contacto del relé K1 de la tostadora de dos ranuras?

> Hay dos valores, y no coinciden:
>
> - 5 A en el diseño: [[P-101 Diseño base#8.3 Dimensionado de componentes]] y [[P-101 Diseño base#9. Lista de componentes]].
> - 10 A en la pieza con precio: [[P-101 Escandallo#1. Piezas con precio publicado]].
>
> Hay una propuesta sin decidir para aclararlo en el escandallo: [[P-101 Aclarar el contacto del relé K1 en el escandallo]].
