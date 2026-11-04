# Lección 08 - Primer modelo con scikit-learn: entrenar, predecir y validar
from pathlib import Path

import numpy as np
import pandas as pd
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error
from sklearn.model_selection import LeaveOneOut, cross_val_predict

DATOS = Path(__file__).resolve().parents[2] / "datos"
df = pd.read_csv(DATOS / "oil_malal_mensual.csv")
df["mes_num"] = df["mes"].str[5:].astype(int)   # 1 = enero ... 12 = diciembre

y = df["consumo_kwh"]

# Modelo A: solo producción (equivale a la línea base)
X_a = df[["produccion_m3"]]
modelo_a = LinearRegression().fit(X_a, y)
print(f"Modelo A: E = {modelo_a.coef_[0]:.4f}·P + {modelo_a.intercept_:.1f}")

# Modelo B: producción + mes del año
X_b = df[["produccion_m3", "mes_num"]]

# Validación "dejar uno fuera": con 23 meses, se entrena 23 veces con 22
# meses y se predice el mes que quedó fuera.
loo = LeaveOneOut()
pred_a = cross_val_predict(LinearRegression(), X_a, y, cv=loo)
pred_b = cross_val_predict(LinearRegression(), X_b, y, cv=loo)
print(f"Error medio (MAE) modelo A: {mean_absolute_error(y, pred_a):6.1f} kWh")
print(f"Error medio (MAE) modelo B: {mean_absolute_error(y, pred_b):6.1f} kWh")

nuevo = pd.DataFrame({"produccion_m3": [150.0]})
print(f"Predicción para 150 m³: {modelo_a.predict(nuevo)[0]:.1f} kWh")
