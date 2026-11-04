# Lección 07 - Regresión lineal con numpy en dos proyectos reales
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

BASE = Path(__file__).resolve().parent
DATOS = Path(__file__).resolve().parents[2] / "datos"
SALIDAS = BASE / "salidas"
SALIDAS.mkdir(exist_ok=True)


def regresion(x, y):
    m, b = np.polyfit(x, y, 1)               # ajuste y = m·x + b
    y_pred = m * x + b
    r2 = 1 - np.sum((y - y_pred) ** 2) / np.sum((y - y.mean()) ** 2)
    return m, b, r2


# Caso 1: línea base energética de Oil Malal
df = pd.read_csv(DATOS / "oil_malal_mensual.csv")
m, b, r2 = regresion(df["produccion_m3"].to_numpy(), df["consumo_kwh"].to_numpy())
print(f"Línea base Oil Malal: E = {m:.4f}·P + {b:.1f}   R² = {r2:.4f}")

# Caso 2: distancia de parada del goniómetro según la velocidad
g = pd.read_csv(DATOS / "goniometro_distancia_parada.csv")
m2, b2, r2b = regresion(g["velocidad_rpm"].to_numpy(), g["distancia_parada_pulsos"].to_numpy())
print(f"Distancia de parada: d = {m2:.1f}·v + {b2:.1f} pulsos   R² = {r2b:.4f}")
print(f"Predicción a 15 rpm: {m2 * 15 + b2:.0f} pulsos")

fig, axes = plt.subplots(1, 2, figsize=(11, 4.2))
x = np.linspace(df["produccion_m3"].min(), df["produccion_m3"].max(), 50)
axes[0].scatter(df["produccion_m3"], df["consumo_kwh"], color="#1F3864")
axes[0].plot(x, m * x + b, color="#E07A1F")
axes[0].set(title="Línea base energética", xlabel="Producción [m³]", ylabel="Consumo [kWh]")
v = np.linspace(0, 20, 50)
axes[1].scatter(g["velocidad_rpm"], g["distancia_parada_pulsos"], color="#1F3864")
axes[1].plot(v, m2 * v + b2, color="#E07A1F")
axes[1].set(title="Goniómetro: distancia de parada", xlabel="Velocidad [rpm]", ylabel="Pulsos")
fig.tight_layout()
fig.savefig(SALIDAS / "regresiones.png", dpi=120)
plt.close(fig)
