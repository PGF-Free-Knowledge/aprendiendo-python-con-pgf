# Lección 01 · Variables y operaciones

**Objetivo:** Guardar datos en variables y operar con ellos, usando el consumo real de la planta Oil Malal y la escala del goniómetro.

**Proyecto asociado:** Tesis Oil Malal (consumo y producción de enero 2022) y sistema de posicionamiento angular (pulsos del encoder).

## Paso a paso

1. Abre VS Code en la carpeta del repositorio `aprendiendo-python-con-pgf`.
2. Abre la terminal integrada: menú **Terminal → New Terminal**.
3. Abre el archivo [`energia_basica.py`](energia_basica.py) y léelo junto con la explicación de abajo.
4. Escribe en la terminal exactamente este comando y presiona **Enter**:

```bash
python lecciones/01_variables_y_operaciones/energia_basica.py
```

5. Compara lo que aparece en tu terminal con el **resultado esperado**.

## Qué hace el código

- `consumo_kwh = 8674.83` crea una variable llamada `consumo_kwh` y le asigna el valor 8674.83. Python la reconoce como número decimal (`float`).
- `consumo_kwh / 1000` divide. Así se convierte de kWh a MWh.
- `consumo_kwh / produccion_m3` calcula el **índice de consumo**: cuántos kWh se gastaron por cada m³ producido.
- `pulsos_por_grado_brazo = 3000` es un número entero (`int`). Dividiendo los pulsos leídos por 3000 se obtienen los grados del brazo del goniómetro.
- `round(valor, 3)` redondea a 3 decimales. `f"{variable:.4f}"` muestra un número con 4 decimales dentro de un texto.
- `type(variable)` indica el tipo de dato.

## Resultado esperado

```text
Planta: Oil Malal
Consumo enero 2022: 8674.83 kWh = 8.675 MWh
Índice de consumo: 119.92 kWh/m³
15000 pulsos = 5.0 ° del brazo = 0.0938 vueltas del motor
Tipo de consumo_kwh: <class 'float'>
Tipo de pulsos_leidos: <class 'int'>
```

## Qué aprendimos

Una variable es un nombre que guarda un valor. Con los operadores `+ - * /` se calculan indicadores de ingeniería como el índice de consumo o la conversión de pulsos a grados.

## Ejercicio

Cambia `consumo_kwh` y `produccion_m3` por los de mayo de 2023 (11503.69 kWh y 314.16 m³) y compara el índice de consumo con el de enero de 2022.
