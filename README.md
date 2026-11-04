# Aprendiendo Python con PGF

Curso práctico de Python, desde lo elemental hasta algoritmos de Machine Learning, **con ejemplos tomados de proyectos reales de ingeniería**: la tesis de gestión energética de la planta Oil Malal y el sistema de posicionamiento angular con servodrive.

Cada lección tiene:

- un programa listo para ejecutar (`.py`);
- un `README.md` con los pasos exactos, la explicación línea por línea y **el resultado real** que debe aparecer en la terminal;
- un ejercicio para practicar.

---

## Antes de empezar

1. Si es tu primera vez con Python, lee el [manual introductorio](manual_aprendiendo_python_con_pgf.md): instalación de Python y VS Code, y los primeros programas.
2. Descarga este repositorio (botón verde **Code → Download ZIP**) y descomprímelo.
3. Abre la carpeta en VS Code.
4. Abre la terminal (**Terminal → New Terminal**) e instala las librerías:

```bash
pip install -r requirements.txt
```

5. Ejecuta las lecciones en orden. Todos los comandos se escriben desde la carpeta principal del repositorio.

---

## Ruta de aprendizaje

```mermaid
flowchart LR
    A[Fundamentos<br/>01–04] --> B[Datos y gráficos<br/>05–06]
    B --> C[Modelos<br/>07–08]
    C --> D[Algoritmos<br/>09–11]
    D --> E[Explicabilidad<br/>12]
```

| Nº | Lección | Qué se aprende | Proyecto |
|---:|---|---|---|
| 01 | [Variables y operaciones](lecciones/01_variables_y_operaciones/README.md) | Variables, tipos de datos, operaciones y conversión de unidades | Oil Malal · Goniómetro |
| 02 | [Condicionales y ciclos](lecciones/02_condicionales_y_ciclos/README.md) | `if`, `else` y `for` para revisar mes a mes | Oil Malal |
| 03 | [Funciones](lecciones/03_funciones/README.md) | `def`, parámetros, valores por defecto y `return` | Oil Malal · Goniómetro |
| 04 | [Listas y diccionarios](lecciones/04_listas_y_diccionarios/README.md) | Leer un CSV, sumar, agrupar y ordenar | Inventario de motores |
| 05 | [pandas: leer y resumir](lecciones/05_pandas_leer_y_resumir/README.md) | DataFrame, estadística, columnas nuevas, `groupby` y filtros | Oil Malal |
| 06 | [Gráficos](lecciones/06_graficos/README.md) | Barras y dispersión con matplotlib | Oil Malal |
| 07 | [Regresión lineal](lecciones/07_regresion_lineal/README.md) | Ajuste de una recta y R² | Línea base · Distancia de parada |
| 08 | [scikit-learn: primer modelo](lecciones/08_scikit_learn_regresion/README.md) | `fit`, `predict` y validación «dejar uno fuera» | Oil Malal |
| 09 | [k vecinos más cercanos](lecciones/09_vecinos_mas_cercanos_knn/README.md) | Clasificación, escalamiento, exactitud y matriz de confusión | Eficiencia mensual |
| 10 | [Árbol de decisión](lecciones/10_arbol_de_decision/README.md) | Reglas legibles y sobreajuste | Eficiencia mensual |
| 11 | [Random Forest](lecciones/11_random_forest/README.md) | Conjunto de árboles e importancia de variables | Consumo mensual |
| 12 | [Explicabilidad](lecciones/12_explicabilidad/README.md) | Importancia por permutación y dependencia parcial | Consumo mensual |

---

## Datos

Los datos están en la carpeta [`datos/`](datos/README.md) y provienen de proyectos reales.

## Estructura

```text
aprendiendo-python-con-pgf/
├── manual_aprendiendo_python_con_pgf.md   Instalación y primeros pasos
├── requirements.txt                       Librerías necesarias
├── datos/                                 Datos reales de los proyectos
└── lecciones/
    ├── 01_variables_y_operaciones/
    ├── ...
    └── 12_explicabilidad/
```

## Más proyectos

Portafolio completo: [PGF_Portfolio](https://github.com/PGF-Free-Knowledge/PGF_Portfolio)
