# Lección 09 - k vecinos más cercanos (KNN): clasificar meses eficientes
from pathlib import Path

import pandas as pd
from sklearn.metrics import accuracy_score, confusion_matrix
from sklearn.model_selection import LeaveOneOut, cross_val_predict
from sklearn.neighbors import KNeighborsClassifier
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler

DATOS = Path(__file__).resolve().parents[2] / "datos"
df = pd.read_csv(DATOS / "oil_malal_mensual.csv")
df["mes_num"] = df["mes"].str[5:].astype(int)

# Etiqueta: 1 = mes eficiente (consumo real <= consumo esperado por la LBEn)
esperado = 9.5209 * df["produccion_m3"] + 8058.7
df["eficiente"] = (df["consumo_kwh"] <= esperado).astype(int)
print("Meses eficientes:", df["eficiente"].sum(), "de", len(df))

X = df[["produccion_m3", "mes_num"]]
y = df["eficiente"]

for k in (1, 3, 5, 7):
    # StandardScaler: pone ambas variables en la misma escala antes de
    # medir distancias (si no, la producción dominaría al mes).
    modelo = make_pipeline(StandardScaler(), KNeighborsClassifier(n_neighbors=k))
    pred = cross_val_predict(modelo, X, y, cv=LeaveOneOut())
    print(f"k = {k}: exactitud {accuracy_score(y, pred):.2f}")

modelo = make_pipeline(StandardScaler(), KNeighborsClassifier(n_neighbors=3))
pred = cross_val_predict(modelo, X, y, cv=LeaveOneOut())
modelo.fit(X, y)
print("\nMatriz de confusión (k = 3) [filas: real 0/1, columnas: predicho 0/1]:")
print(confusion_matrix(y, pred))

nuevo = pd.DataFrame({"produccion_m3": [250.0], "mes_num": [5]})
print("\nMes nuevo con 250 m³ en mayo ->", "eficiente" if modelo.predict(nuevo)[0] else "no eficiente")
