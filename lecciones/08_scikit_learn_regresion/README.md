# Lección 08 · Primer modelo con scikit-learn

**Objetivo:** Entrenar un modelo con scikit-learn, predecir y medir su error con validación cruzada.

**Proyecto asociado:** Tesis Oil Malal.

## Paso a paso

1. Abre VS Code en la carpeta del repositorio `aprendiendo-python-con-pgf`.
2. Abre la terminal integrada: menú **Terminal → New Terminal**.
3. Abre el archivo [`regresion_sklearn.py`](regresion_sklearn.py) y léelo junto con la explicación de abajo.
4. Escribe en la terminal exactamente este comando y presiona **Enter**:

```bash
python lecciones/08_scikit_learn_regresion/regresion_sklearn.py
```

5. Compara lo que aparece en tu terminal con el **resultado esperado**.

## Qué hace el código

- Toda la librería sigue el mismo patrón: `modelo = Clase()` → `modelo.fit(X, y)` → `modelo.predict(X_nuevo)`.
- `X` son las variables de entrada (tabla) e `y` lo que se quiere predecir (columna).
- `LeaveOneOut()` (dejar uno fuera) entrena 23 veces, cada vez sin un mes, y predice ese mes. Así se mide el error en datos que el modelo no vio.
- `mean_absolute_error` (MAE) es el error promedio en kWh, sin importar el signo.
- El modelo B agrega el mes del año. Su error **no baja**: con 23 datos, agregar variables no siempre mejora.

## Resultado esperado

```text
Modelo A: E = 9.5210·P + 8058.7
Error medio (MAE) modelo A:  264.0 kWh
Error medio (MAE) modelo B:  267.4 kWh
Predicción para 150 m³: 9486.8 kWh
```

## Qué aprendimos

Un modelo se juzga por su error en datos que no conoce, no por cómo se ajusta a los de entrenamiento.

## Ejercicio

Agrega como variable el año (`df["mes"].str[:4].astype(int)`) y revisa si el MAE cambia.
