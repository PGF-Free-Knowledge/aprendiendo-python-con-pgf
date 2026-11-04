# Lección 07 · Regresión lineal con numpy

**Objetivo:** Ajustar una recta a datos medidos y evaluar qué tan bien explica los datos (R²), en dos proyectos distintos.

**Proyecto asociado:** Tesis Oil Malal (línea base energética) y goniómetro (distancia de parada medida a 20, 10, 5, 2 y 1 rpm).

## Paso a paso

1. Abre VS Code en la carpeta del repositorio `aprendiendo-python-con-pgf`.
2. Abre la terminal integrada: menú **Terminal → New Terminal**.
3. Abre el archivo [`linea_base_y_goniometro.py`](linea_base_y_goniometro.py) y léelo junto con la explicación de abajo.
4. Escribe en la terminal exactamente este comando y presiona **Enter**:

```bash
python lecciones/07_regresion_lineal/linea_base_y_goniometro.py
```

5. Compara lo que aparece en tu terminal con el **resultado esperado**.

## Qué hace el código

- `np.polyfit(x, y, 1)` busca la recta `y = m·x + b` que minimiza la suma de errores al cuadrado. El `1` indica grado 1 (recta).
- `R²` compara el error del modelo con la variación total de los datos: 1 es ajuste perfecto, 0 es no explicar nada.
- En Oil Malal se obtiene exactamente la línea base de la tesis: E = 9,5209·P + 8058,7 con R² = 0,8376.
- En el goniómetro, la distancia que recorre el eje después de la orden de parada crece en forma lineal con la velocidad; la recta permite anticipar la parada a cualquier velocidad.

## Resultado esperado

```text
Línea base Oil Malal: E = 9.5210·P + 8058.7   R² = 0.8376
Distancia de parada: d = 131.4·v + 139.9 pulsos   R² = 0.9999
Predicción a 15 rpm: 2111 pulsos
```

![regresiones](salidas/regresiones.png)

## Qué aprendimos

La misma herramienta sirve para la gestión energética y para el control de movimiento: medir, ajustar un modelo y usarlo para predecir.

## Ejercicio

Usa la recta del goniómetro para estimar la distancia de parada a 8 rpm y conviértela a grados del eje del motor (160 000 pulsos por vuelta).
