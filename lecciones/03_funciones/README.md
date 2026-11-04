# Lección 03 · Funciones

**Objetivo:** Escribir funciones reutilizables para cálculos que se repiten en los proyectos.

**Proyecto asociado:** Tesis Oil Malal (línea base e índice de consumo) y goniómetro (conversión de pulsos a grados).

## Paso a paso

1. Abre VS Code en la carpeta del repositorio `aprendiendo-python-con-pgf`.
2. Abre la terminal integrada: menú **Terminal → New Terminal**.
3. Abre el archivo [`funciones_energia.py`](funciones_energia.py) y léelo junto con la explicación de abajo.
4. Escribe en la terminal exactamente este comando y presiona **Enter**:

```bash
python lecciones/03_funciones/funciones_energia.py
```

5. Compara lo que aparece en tu terminal con el **resultado esperado**.

## Qué hace el código

- `def consumo_esperado(produccion_m3, pendiente=9.5209, intercepto=8058.7):` define una función. Lo que va entre paréntesis son sus **parámetros**.
- `pendiente=9.5209` es un **valor por defecto**: si no se entrega otro valor, se usa ese.
- El texto entre triples comillas (`"""..."""`) documenta qué hace la función.
- `return` entrega el resultado a quien llamó a la función.
- `pulsos_a_grados(20000, 444.44)` usa la misma función con otra escala: 444,44 pulsos por grado del eje del motor.

## Resultado esperado

```text
Consumo esperado con 150 m³: 9486.8 kWh
Índice de consumo mayo 2023: 36.62 kWh/m³
540000 pulsos = 180.0 ° del brazo
Con otra escala (444.44 pulsos/°): 45.0 °
```

## Qué aprendimos

Una función empaqueta un cálculo con un nombre. Se escribe una vez y se usa muchas veces, con distintos datos.

## Ejercicio

Escribe una función `grados_a_pulsos(grados, pulsos_por_grado=3000)` que haga el cálculo inverso y pruébala con 45°.
