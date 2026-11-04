# Lección 03 - Funciones: escribir una vez, usar muchas veces


def consumo_esperado(produccion_m3, pendiente=9.5209, intercepto=8058.7):
    """Consumo según la línea base energética de la tesis [kWh]."""
    return pendiente * produccion_m3 + intercepto


def indice_consumo(consumo_kwh, produccion_m3):
    """kWh consumidos por cada m³ producido."""
    return consumo_kwh / produccion_m3


def pulsos_a_grados(pulsos, pulsos_por_grado=3000):
    """Convierte pulsos del encoder a grados del brazo del goniómetro."""
    return pulsos / pulsos_por_grado


print("Consumo esperado con 150 m³:", round(consumo_esperado(150), 1), "kWh")
print("Índice de consumo mayo 2023:", round(indice_consumo(11503.69, 314.16), 2), "kWh/m³")
print("540000 pulsos =", pulsos_a_grados(540000), "° del brazo")
print("Con otra escala (444.44 pulsos/°):", round(pulsos_a_grados(20000, 444.44), 2), "°")
