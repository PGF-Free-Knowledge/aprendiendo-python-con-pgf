# Lección 05 - pandas: leer, explorar y resumir datos reales
from pathlib import Path

import pandas as pd

DATOS = Path(__file__).resolve().parents[2] / "datos"

df = pd.read_csv(DATOS / "oil_malal_mensual.csv")
print("Primeras filas:")
print(df.head())
print("\nTamaño (filas, columnas):", df.shape)

print("\nEstadística descriptiva:")
print(df[["produccion_m3", "consumo_kwh"]].describe().round(1))

# Nueva columna calculada
df["indice_kwh_m3"] = df["consumo_kwh"] / df["produccion_m3"]

# Columna con el año y promedio por año
df["anio"] = df["mes"].str[:4]
print("\nPromedio por año:")
print(df.groupby("anio")[["produccion_m3", "consumo_kwh"]].mean().round(1))

# Filtrar: meses con producción sobre 200 m³
print("\nMeses con producción > 200 m³:")
print(df[df["produccion_m3"] > 200][["mes", "produccion_m3", "consumo_kwh"]])

fila_max = df.loc[df["consumo_kwh"].idxmax()]
print(f"\nMes de mayor consumo: {fila_max['mes']} ({fila_max['consumo_kwh']} kWh)")
