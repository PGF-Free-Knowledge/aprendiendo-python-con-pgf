# Lección 02 - Condicionales (if) y ciclos (for)
# Se compara cada mes con la línea base energética de la tesis:
#   consumo esperado = 9,5209 · producción + 8058,7

PENDIENTE = 9.5209
INTERCEPTO = 8058.7

# Primeros seis meses válidos de 2022: (mes, producción m³, consumo kWh)
meses = [
    ("2022-01", 72.34, 8674.83),
    ("2022-03", 104.70, 9689.25),
    ("2022-04", 198.86, 9823.56),
    ("2022-05", 265.41, 10503.89),
    ("2022-06", 188.36, 9931.33),
    ("2022-07", 177.70, 9668.73),
]

sobre = 0
for mes, produccion, consumo in meses:
    esperado = PENDIENTE * produccion + INTERCEPTO
    diferencia = consumo - esperado
    if diferencia > 0:
        estado = "SOBRE la línea base"
        sobre = sobre + 1
    else:
        estado = "bajo la línea base"
    print(f"{mes}: real {consumo:8.1f} | esperado {esperado:8.1f} | {diferencia:+7.1f} kWh -> {estado}")

print(f"\nMeses sobre la línea base: {sobre} de {len(meses)}")
