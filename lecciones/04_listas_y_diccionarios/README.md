# Lección 04 · Listas y diccionarios

**Objetivo:** Leer un inventario de equipos, guardarlo en una lista de diccionarios y calcular totales, agrupaciones y rankings sin usar librerías externas.

**Proyecto asociado:** Tesis Oil Malal: inventario de motores y bombas de la revisión energética (`datos/oil_malal_motores.csv`).

## Paso a paso

1. Abre VS Code en la carpeta del repositorio `aprendiendo-python-con-pgf`.
2. Abre la terminal integrada: menú **Terminal → New Terminal**.
3. Abre el archivo [`inventario_motores.py`](inventario_motores.py) y léelo junto con la explicación de abajo.
4. Escribe en la terminal exactamente este comando y presiona **Enter**:

```bash
python lecciones/04_listas_y_diccionarios/inventario_motores.py
```

5. Compara lo que aparece en tu terminal con el **resultado esperado**.

## Qué hace el código

- `Path(__file__).resolve().parents[2] / "datos"` construye la ruta a la carpeta `datos` desde la ubicación del script. Así el programa funciona en cualquier computador.
- `csv.DictReader(f)` lee cada fila del CSV como un **diccionario**: `{"equipo": "Bomba de pozo", "potencia_kw": "0.7", ...}`.
- `float(fila["potencia_kw"])` convierte el texto leído en número.
- `equipos.append(fila)` agrega el diccionario al final de la **lista** `equipos`.
- `por_area.get(area, 0)` busca el valor acumulado del área; si aún no existe, parte en 0.
- `sorted(equipos, key=lambda e: e["kwh_mes"], reverse=True)[:3]` ordena de mayor a menor consumo y toma los tres primeros.

## Resultado esperado

```text
Equipos en el inventario: 20
Primer equipo: Bomba de pozo - 0.7 kW
Potencia instalada total: 84.4 kW

Consumo mensual por área [kWh/mes]:
  Agua jabonosa y aditivos     385.2
  Emulsión                     291.6
  Almacenamiento               100.8
  Nodriza                      741.6

Tres equipos de mayor consumo:
  Motor de mezcladora           403.2 kWh/mes
  Bomba de asfalto in           201.6 kWh/mes
  Motor rotador emulsión        147.6 kWh/mes
```

## Qué aprendimos

Una lista guarda elementos en orden; un diccionario guarda pares clave → valor. Con ambos se puede organizar un inventario técnico y responder preguntas como «¿qué área consume más?».

## Ejercicio

Lee `datos/oil_malal_aire_acondicionado.csv` de la misma forma y calcula el consumo anual total de los equipos de aire acondicionado.
