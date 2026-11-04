# Lección 02 · Condicionales y ciclos

**Objetivo:** Recorrer varios meses con un ciclo `for` y decidir con `if` si cada mes consumió más o menos de lo esperado según la línea base energética.

**Proyecto asociado:** Tesis Oil Malal: línea base E = 9,5209·P + 8058,7.

## Paso a paso

1. Abre VS Code en la carpeta del repositorio `aprendiendo-python-con-pgf`.
2. Abre la terminal integrada: menú **Terminal → New Terminal**.
3. Abre el archivo [`clasificar_meses.py`](clasificar_meses.py) y léelo junto con la explicación de abajo.
4. Escribe en la terminal exactamente este comando y presiona **Enter**:

```bash
python lecciones/02_condicionales_y_ciclos/clasificar_meses.py
```

5. Compara lo que aparece en tu terminal con el **resultado esperado**.

## Qué hace el código

- `PENDIENTE` e `INTERCEPTO` se escriben en mayúsculas porque son constantes: no cambian durante el programa.
- `meses` es una **lista** de **tuplas**. Cada tupla tiene tres datos: mes, producción y consumo.
- `for mes, produccion, consumo in meses:` toma una tupla a la vez y separa sus tres valores en tres variables.
- `esperado = PENDIENTE * produccion + INTERCEPTO` calcula lo que debió consumir ese mes según la línea base.
- `if diferencia > 0:` pregunta si el consumo real superó lo esperado. Si es verdad, ejecuta el bloque indentado; si no, ejecuta el bloque de `else:`.
- `sobre = sobre + 1` cuenta cuántos meses quedaron sobre la línea base.

## Resultado esperado

```text
2022-01: real   8674.8 | esperado   8747.4 |   -72.6 kWh -> bajo la línea base
2022-03: real   9689.2 | esperado   9055.5 |  +633.7 kWh -> SOBRE la línea base
2022-04: real   9823.6 | esperado   9952.0 |  -128.5 kWh -> bajo la línea base
2022-05: real  10503.9 | esperado  10585.6 |   -81.8 kWh -> bajo la línea base
2022-06: real   9931.3 | esperado   9852.1 |   +79.3 kWh -> SOBRE la línea base
2022-07: real   9668.7 | esperado   9750.6 |   -81.8 kWh -> bajo la línea base

Meses sobre la línea base: 2 de 6
```

## Qué aprendimos

Un ciclo repite instrucciones para cada elemento de una lista; un condicional elige qué hacer según una comparación. Juntos permiten revisar el desempeño mes a mes.

## Ejercicio

Agrega a la lista los meses de agosto a diciembre de 2022 (están en `datos/oil_malal_mensual.csv`) y vuelve a contar cuántos quedan sobre la línea base.
