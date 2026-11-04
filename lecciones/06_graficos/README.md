# Lección 06 · Gráficos con matplotlib

**Objetivo:** Crear y guardar dos gráficos: el consumo mensual y la relación entre consumo y producción.

**Proyecto asociado:** Tesis Oil Malal.

## Paso a paso

1. Abre VS Code en la carpeta del repositorio `aprendiendo-python-con-pgf`.
2. Abre la terminal integrada: menú **Terminal → New Terminal**.
3. Abre el archivo [`graficos_oil_malal.py`](graficos_oil_malal.py) y léelo junto con la explicación de abajo.
4. Escribe en la terminal exactamente este comando y presiona **Enter**:

```bash
python lecciones/06_graficos/graficos_oil_malal.py
```

5. Compara lo que aparece en tu terminal con el **resultado esperado**.

## Qué hace el código

- `SALIDAS.mkdir(exist_ok=True)` crea la carpeta `salidas` si no existe.
- `fig, ax = plt.subplots(figsize=(10, 4))` crea una figura de 10 × 4 pulgadas con un área de gráfico `ax`.
- `ax.bar(x, y)` dibuja barras; `ax.scatter(x, y)` dibuja puntos.
- `ax.set_title`, `ax.set_xlabel` y `ax.set_ylabel` ponen el título y los nombres de los ejes.
- `fig.savefig(ruta, dpi=120)` guarda la imagen; `plt.close(fig)` libera la memoria.

## Resultado esperado

```text
Gráficos guardados en: lecciones/06_graficos/salidas
```

![consumo_mensual](salidas/consumo_mensual.png)

![consumo_vs_produccion](salidas/consumo_vs_produccion.png)

## Qué aprendimos

Un gráfico de dispersión muestra que el consumo sube con la producción: es la relación que la lección 07 convierte en una ecuación.

## Ejercicio

Agrega un tercer gráfico de líneas con el índice de consumo de cada mes.
