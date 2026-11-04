# Lección 10 - Árbol de decisión: reglas que se pueden leer
from pathlib import Path

import pandas as pd
from sklearn.metrics import accuracy_score
from sklearn.model_selection import LeaveOneOut, cross_val_predict
from sklearn.tree import DecisionTreeClassifier, export_text

DATOS = Path(__file__).resolve().parents[2] / "datos"
df = pd.read_csv(DATOS / "oil_malal_mensual.csv")
df["mes_num"] = df["mes"].str[5:].astype(int)
df["eficiente"] = (df["consumo_kwh"] <= 9.5209 * df["produccion_m3"] + 8058.7).astype(int)

X = df[["produccion_m3", "mes_num"]]
y = df["eficiente"]

for profundidad in (1, 2, 3):
    arbol = DecisionTreeClassifier(max_depth=profundidad, random_state=0)
    pred = cross_val_predict(arbol, X, y, cv=LeaveOneOut())
    print(f"Profundidad {profundidad}: exactitud {accuracy_score(y, pred):.2f}")

arbol = DecisionTreeClassifier(max_depth=2, random_state=0).fit(X, y)
print("\nReglas del árbol (profundidad 2):")
print(export_text(arbol, feature_names=list(X.columns)))
