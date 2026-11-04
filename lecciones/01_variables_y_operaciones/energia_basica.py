# Lección 01 - Variables y operaciones
# Datos reales: enero de 2022 en la planta Oil Malal y escala del goniómetro.

# --- Variables numéricas (float) ---------------------------------------
consumo_kwh = 8674.83      # consumo eléctrico de enero 2022 [kWh]
produccion_m3 = 72.34      # producción de emulsión de enero 2022 [m³]

# --- Operaciones ----------------------------------------------------------
consumo_mwh = consumo_kwh / 1000                 # conversión de unidades
indice_consumo = consumo_kwh / produccion_m3     # kWh por cada m³ producido

# --- Variables enteras (int) del goniómetro -------------------------------
pulsos_por_vuelta_motor = 160000   # resolución medida del encoder
pulsos_por_grado_brazo = 3000      # escala del brazo del goniómetro
pulsos_leidos = 15000              # lectura de ejemplo para el cálculo

grados_brazo = pulsos_leidos / pulsos_por_grado_brazo
vueltas_motor = pulsos_leidos / pulsos_por_vuelta_motor

# --- Texto (str) y resultados ---------------------------------------------
planta = "Oil Malal"
print("Planta:", planta)
print("Consumo enero 2022:", consumo_kwh, "kWh =", round(consumo_mwh, 3), "MWh")
print("Índice de consumo:", round(indice_consumo, 2), "kWh/m³")
print(f"{pulsos_leidos} pulsos = {grados_brazo} ° del brazo = {vueltas_motor:.4f} vueltas del motor")
print("Tipo de consumo_kwh:", type(consumo_kwh))
print("Tipo de pulsos_leidos:", type(pulsos_leidos))
