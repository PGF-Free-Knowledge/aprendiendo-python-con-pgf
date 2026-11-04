# Lección 11 · Random Forest

**Objetivo:** Predecir el consumo mensual con un bosque de árboles y compararlo con la regresión lineal.

**Proyecto asociado:** Tesis Oil Malal.

## Paso a paso

1. Abre VS Code en la carpeta del repositorio `aprendiendo-python-con-pgf`.
2. Abre la terminal integrada: menú **Terminal → New Terminal**.
3. Abre el archivo [`random_forest_consumo.py`](random_forest_consumo.py) y léelo junto con la explicación de abajo.
4. Escribe en la terminal exactamente este comando y presiona **Enter**:

```bash
python lecciones/11_random_forest/random_forest_consumo.py
```

5. Compara lo que aparece en tu terminal con el **resultado esperado**.

## Qué hace el código

- Random Forest entrena muchos árboles (`n_estimators=300`), cada uno con una muestra distinta de los datos, y promedia sus predicciones.
- `min_samples_leaf=2` obliga a que cada hoja tenga al menos 2 meses, para no memorizar casos sueltos.
- Con 23 meses, el bosque comete **más error** que la recta: la relación consumo–producción es casi lineal y un modelo más complejo no aporta.
- `feature_importances_` indica cuánto usó el bosque cada variable: la producción domina.

## Resultado esperado

```text
MAE regresión lineal :  267.4 kWh
MAE Random Forest    :  349.1 kWh

Importancia de variables (Random Forest):
  produccion_m3  0.96
  mes_num        0.04

Predicción para 150 m³ en junio: 9709.6 kWh
```

## Qué aprendimos

Un algoritmo más avanzado no es automáticamente mejor. Se elige según los datos y se compara siempre con un modelo simple de referencia.

## Ejercicio

Cambia `min_samples_leaf` a 1 y a 4, y observa cómo cambia el MAE.
