# Lección 06 - Gráficos con matplotlib
from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd

BASE = Path(__file__).resolve().parent
DATOS = Path(__file__).resolve().parents[2] / "datos"
SALIDAS = BASE / "salidas"
SALIDAS.mkdir(exist_ok=True)

df = pd.read_csv(DATOS / "oil_malal_mensual.csv")

# Gráfico 1: barras de consumo mensual
fig, ax = plt.subplots(figsize=(10, 4))
ax.bar(df["mes"], df["consumo_kwh"], color="#1F3864")
ax.set_title("Consumo eléctrico mensual - Oil Malal")
ax.set_ylabel("kWh/mes")
ax.tick_params(axis="x", rotation=90)
fig.tight_layout()
fig.savefig(SALIDAS / "consumo_mensual.png", dpi=120)
plt.close(fig)

# Gráfico 2: dispersión consumo vs producción
fig, ax = plt.subplots(figsize=(6, 4.5))
ax.scatter(df["produccion_m3"], df["consumo_kwh"], color="#E07A1F")
ax.set_title("Consumo vs producción")
ax.set_xlabel("Producción [m³/mes]")
ax.set_ylabel("Consumo [kWh/mes]")
ax.grid(alpha=0.3)
fig.tight_layout()
fig.savefig(SALIDAS / "consumo_vs_produccion.png", dpi=120)
plt.close(fig)

print("Gráficos guardados en:", SALIDAS)
