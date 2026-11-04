# Lección 04 - Listas y diccionarios con el inventario de motores de Oil Malal
import csv
from pathlib import Path

ARCHIVO = Path(__file__).resolve().parents[2] / "datos" / "oil_malal_motores.csv"

# 1) Leer el CSV: cada fila es un diccionario {columna: valor}
equipos = []
with open(ARCHIVO, encoding="utf-8") as f:
    for fila in csv.DictReader(f):
        fila["potencia_kw"] = float(fila["potencia_kw"])
        fila["kwh_mes"] = float(fila["kwh_mes"])
        equipos.append(fila)

print("Equipos en el inventario:", len(equipos))
print("Primer equipo:", equipos[0]["equipo"], "-", equipos[0]["potencia_kw"], "kW")

# 2) Sumar con un ciclo
potencia_total = 0
for e in equipos:
    potencia_total += e["potencia_kw"]
print("Potencia instalada total:", round(potencia_total, 1), "kW")

# 3) Agrupar en un diccionario: consumo mensual por área
por_area = {}
for e in equipos:
    area = e["area"]
    por_area[area] = por_area.get(area, 0) + e["kwh_mes"]
print("\nConsumo mensual por área [kWh/mes]:")
for area, kwh in por_area.items():
    print(f"  {area:<26} {kwh:7.1f}")

# 4) Ordenar la lista: los 3 equipos de mayor consumo
top = sorted(equipos, key=lambda e: e["kwh_mes"], reverse=True)[:3]
print("\nTres equipos de mayor consumo:")
for e in top:
    print(f"  {e['equipo']:<28} {e['kwh_mes']:6.1f} kWh/mes")
