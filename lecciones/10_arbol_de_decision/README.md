# Lección 10 · Árbol de decisión

**Objetivo:** Entrenar un árbol de decisión y leer sus reglas en forma de preguntas «si… entonces…».

**Proyecto asociado:** Tesis Oil Malal (misma etiqueta de eficiencia de la lección 09).

## Paso a paso

1. Abre VS Code en la carpeta del repositorio `aprendiendo-python-con-pgf`.
2. Abre la terminal integrada: menú **Terminal → New Terminal**.
3. Abre el archivo [`arbol_eficiencia.py`](arbol_eficiencia.py) y léelo junto con la explicación de abajo.
4. Escribe en la terminal exactamente este comando y presiona **Enter**:

```bash
python lecciones/10_arbol_de_decision/arbol_eficiencia.py
```

5. Compara lo que aparece en tu terminal con el **resultado esperado**.

## Qué hace el código

- Un árbol divide los datos con preguntas simples, por ejemplo `mes_num <= 8.5`.
- `max_depth` limita cuántas preguntas seguidas puede hacer. Más profundidad = reglas más específicas.
- Con profundidad 1 la exactitud es la más alta; al aumentar la profundidad baja. Es **sobreajuste**: el árbol memoriza casos particulares que no se repiten.
- `export_text` imprime las reglas para leerlas directamente.

## Resultado esperado

```text
Profundidad 1: exactitud 0.74
Profundidad 2: exactitud 0.65
Profundidad 3: exactitud 0.52

Reglas del árbol (profundidad 2):
|--- mes_num <= 8.50
|   |--- produccion_m3 <= 289.79
|   |   |--- class: 1
|   |--- produccion_m3 >  289.79
|   |   |--- class: 0
|--- mes_num >  8.50
|   |--- produccion_m3 <= 115.46
|   |   |--- class: 0
|   |--- produccion_m3 >  115.46
|   |   |--- class: 0
```

## Qué aprendimos

Los árboles son fáciles de explicar, pero con pocos datos conviene mantenerlos simples.

## Ejercicio

Interpreta la regla de profundidad 1: ¿qué meses del año tienden a ser eficientes?
