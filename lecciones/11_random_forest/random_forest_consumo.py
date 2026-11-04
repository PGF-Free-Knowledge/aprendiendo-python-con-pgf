# Lección 11 - Random Forest: muchos árboles que votan
from pathlib import Path

import pandas as pd
from sklearn.ensemble import RandomForestRegressor
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error
from sklearn.model_selection import LeaveOneOut, cross_val_predict

DATOS = Path(__file__).resolve().parents[2] / "datos"
df = pd.read_csv(DATOS / "oil_malal_mensual.csv")
df["mes_num"] = df["mes"].str[5:].astype(int)

X = df[["produccion_m3", "mes_num"]]
y = df["consumo_kwh"]
loo = LeaveOneOut()

lineal = cross_val_predict(LinearRegression(), X, y, cv=loo)
bosque = RandomForestRegressor(n_estimators=300, min_samples_leaf=2, random_state=0)
pred_rf = cross_val_predict(bosque, X, y, cv=loo)

print(f"MAE regresión lineal : {mean_absolute_error(y, lineal):6.1f} kWh")
print(f"MAE Random Forest    : {mean_absolute_error(y, pred_rf):6.1f} kWh")

bosque.fit(X, y)
print("\nImportancia de variables (Random Forest):")
for nombre, valor in zip(X.columns, bosque.feature_importances_):
    print(f"  {nombre:<14} {valor:.2f}")
print(f"\nPredicción para 150 m³ en junio: {bosque.predict(pd.DataFrame({'produccion_m3': [150.0], 'mes_num': [6]}))[0]:.1f} kWh")
