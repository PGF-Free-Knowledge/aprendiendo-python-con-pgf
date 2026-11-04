# Lección 09 · k vecinos más cercanos (KNN)

**Objetivo:** Clasificar cada mes como eficiente o no eficiente mirando a los meses más parecidos.

**Proyecto asociado:** Tesis Oil Malal: un mes es eficiente si su consumo real no supera el esperado por la línea base.

## Paso a paso

1. Abre VS Code en la carpeta del repositorio `aprendiendo-python-con-pgf`.
2. Abre la terminal integrada: menú **Terminal → New Terminal**.
3. Abre el archivo [`knn_eficiencia.py`](knn_eficiencia.py) y léelo junto con la explicación de abajo.
4. Escribe en la terminal exactamente este comando y presiona **Enter**:

```bash
python lecciones/09_vecinos_mas_cercanos_knn/knn_eficiencia.py
```

5. Compara lo que aparece en tu terminal con el **resultado esperado**.

## Qué hace el código

- La **etiqueta** `eficiente` vale 1 si `consumo_kwh <= 9.5209·P + 8058.7` y 0 si no.
- KNN guarda todos los meses de entrenamiento. Para un mes nuevo, busca los `k` meses más cercanos (en producción y mes del año) y vota.
- `StandardScaler` lleva las variables a la misma escala; sin él, la producción (40 a 314) pesaría mucho más que el mes (1 a 12) al medir distancias.
- Se prueban `k = 1, 3, 5, 7` y se mide la **exactitud**: la fracción de meses bien clasificados.
- La **matriz de confusión** muestra los aciertos y errores por clase.

## Resultado esperado

```text
Meses eficientes: 13 de 23
k = 1: exactitud 0.52
k = 3: exactitud 0.48
k = 5: exactitud 0.57
k = 7: exactitud 0.57

Matriz de confusión (k = 3) [filas: real 0/1, columnas: predicho 0/1]:
[[2 8]
 [4 9]]

Mes nuevo con 250 m³ en mayo -> eficiente
```

## Qué aprendimos

Con estas dos variables, KNN acierta poco más que al azar. Es un resultado honesto: la eficiencia de un mes depende de factores que no están en los datos (operación, equipos encendidos, clima). El modelo solo puede aprender de la información que recibe.

## Ejercicio

Cambia las variables de entrada por solo `produccion_m3` y compara la exactitud.
