# Lección 05 · pandas: leer y resumir datos

**Objetivo:** Usar pandas para leer los 23 meses válidos de la tesis, explorarlos, crear columnas nuevas, agrupar y filtrar.

**Proyecto asociado:** Tesis Oil Malal (`datos/oil_malal_mensual.csv`).

## Paso a paso

1. Abre VS Code en la carpeta del repositorio `aprendiendo-python-con-pgf`.
2. Abre la terminal integrada: menú **Terminal → New Terminal**.
3. Abre el archivo [`resumen_oil_malal.py`](resumen_oil_malal.py) y léelo junto con la explicación de abajo.
4. Escribe en la terminal exactamente este comando y presiona **Enter**:

```bash
python lecciones/05_pandas_leer_y_resumir/resumen_oil_malal.py
```

5. Compara lo que aparece en tu terminal con el **resultado esperado**.

## Qué hace el código

- `pd.read_csv(...)` carga el archivo en un **DataFrame**: una tabla con filas y columnas.
- `df.head()` muestra las 5 primeras filas; `df.shape` entrega (filas, columnas).
- `df.describe()` calcula promedio, desviación estándar, mínimo, cuartiles y máximo.
- `df["indice_kwh_m3"] = df["consumo_kwh"] / df["produccion_m3"]` crea una columna calculando fila por fila.
- `df["mes"].str[:4]` toma los 4 primeros caracteres del texto `2022-01`, es decir, el año.
- `df.groupby("anio")[...].mean()` agrupa por año y calcula el promedio de cada grupo.
- `df[df["produccion_m3"] > 200]` filtra: deja solo las filas que cumplen la condición.
- `df["consumo_kwh"].idxmax()` entrega la fila donde está el máximo.

## Resultado esperado

```text
Primeras filas:
       mes  produccion_m3  consumo_kwh
0  2022-01          72.34      8674.83
1  2022-03         104.70      9689.25
2  2022-04         198.86      9823.56
3  2022-05         265.41     10503.89
4  2022-06         188.36      9931.33

Tamaño (filas, columnas): (23, 3)

Estadística descriptiva:
       produccion_m3  consumo_kwh
count           23.0         23.0
mean           146.5       9453.9
std             70.2        730.6
min             41.0       8468.2
25%             93.0       8903.3
50%            118.9       9633.2
75%            194.5       9810.0
max            314.2      11503.7

Promedio por año:
      produccion_m3  consumo_kwh
anio                            
2022          147.4       9488.6
2023          145.8       9422.1

Meses con producción > 200 m³:
        mes  produccion_m3  consumo_kwh
3   2022-05         265.41     10503.89
14  2023-04         214.56      9796.50
15  2023-05         314.16     11503.69
17  2023-07         212.12     10051.65

Mes de mayor consumo: 2023-05 (11503.69 kWh)
```

## Qué aprendimos

pandas hace en una línea lo que con listas toma varias: leer, resumir, agrupar y filtrar tablas de datos reales.

## Ejercicio

Calcula el índice de consumo promedio de 2022 y de 2023 usando `groupby`.
