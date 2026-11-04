# Lección 12 - Explicar un modelo: importancia por permutación y dependencia parcial
from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd
from sklearn.ensemble import RandomForestRegressor
from sklearn.inspection import PartialDependenceDisplay, permutation_importance

BASE = Path(__file__).resolve().parent
DATOS = Path(__file__).resolve().parents[2] / "datos"
SALIDAS = BASE / "salidas"
SALIDAS.mkdir(exist_ok=True)

df = pd.read_csv(DATOS / "oil_malal_mensual.csv")
df["mes_num"] = df["mes"].str[5:].astype(int)
X = df[["produccion_m3", "mes_num"]]
y = df["consumo_kwh"]

modelo = RandomForestRegressor(n_estimators=300, min_samples_leaf=2, random_state=0).fit(X, y)

# Permutación: si desordeno una variable y el error sube mucho, esa variable importa.
r = permutation_importance(modelo, X, y, n_repeats=50, random_state=0)
print("Importancia por permutación (aumento del error al desordenar):")
for nombre, media, desv in zip(X.columns, r.importances_mean, r.importances_std):
    print(f"  {nombre:<14} {media:.3f} ± {desv:.3f}")

# Dependencia parcial: cómo cambia la predicción al variar la producción.
fig, ax = plt.subplots(figsize=(6, 4.5))
PartialDependenceDisplay.from_estimator(modelo, X, ["produccion_m3"], ax=ax)
ax.set_title("Efecto de la producción en el consumo predicho")
fig.tight_layout()
fig.savefig(SALIDAS / "dependencia_parcial.png", dpi=120)
plt.close(fig)
print("\nGráfico guardado en:", SALIDAS / "dependencia_parcial.png")
