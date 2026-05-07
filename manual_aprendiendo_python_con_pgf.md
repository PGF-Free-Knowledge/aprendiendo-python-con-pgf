# Aprendiendo algo de Python con PGF

## Introducción

Python es uno de los lenguajes de programación más utilizados actualmente en:

- Ingeniería
- Ciencia de datos
- Automatización
- Electrónica
- Inteligencia Artificial
- Desarrollo web
- Control industrial

Una de sus grandes ventajas es que permite comenzar con programas simples y luego evolucionar hacia proyectos mucho más complejos.

Este manual está pensado para aprender Python paso a paso utilizando:

- Visual Studio Code (VS Code)
- Python 3
- Terminal integrada
- Librerías básicas y avanzadas

---

# 1. Instalación Inicial

## 1.1 Instalar Python

Descargar Python desde:

https://www.python.org/downloads/

Durante la instalación:

✅ Marcar la opción:

```text
Add Python to PATH
```

Esto es fundamental para poder ejecutar Python desde la terminal.

---

## 1.2 Instalar VS Code

Descargar desde:

https://code.visualstudio.com/

---

## 1.3 Instalar la extensión de Python

Abrir VS Code:

```text
Extensions → Buscar “Python” → Instalar
```

La extensión oficial es de Microsoft.

---

# 2. Estructura Profesional de un Proyecto

Una buena práctica es organizar los archivos.

## 2.1 Estructura recomendada

```text
mi_proyecto/
│
├── data/
├── scripts/
├── outputs/
└── README.md
```

---

## 2.2 Significado de cada carpeta

### data/

Contiene:

- Archivos CSV
- Excel
- Bases de datos
- Información de entrada

Ejemplo:

```text
autos.csv
ventas.xlsx
```

---

### scripts/

Contiene:

- Programas Python
- Códigos principales

Ejemplo:

```text
analisis.py
grafico.py
```

---

### outputs/

Contiene:

- Resultados
- Gráficos
- Informes
- Imágenes exportadas

Ejemplo:

```text
grafico.png
reporte.pdf
```

---

## 2.3 Crear proyecto en VS Code

1. Crear carpeta:

```text
mi_proyecto
```

2. Dentro crear:

```text
data
scripts
outputs
```

3. Abrir carpeta en VS Code:

```text
File → Open Folder
```

---

# 3. Primer Programa en Python

## 3.1 Crear archivo Python

En la carpeta scripts:

```text
primer_programa.py
```

---

## 3.2 Código

```python
print("Estoy aprendiendo Python con PGF")
```

---

## 3.3 Explicación línea por línea

### print()

La función:

```python
print()
```

permite mostrar información en pantalla.

---

### "Estoy aprendiendo Python con PGF"

El texto entre comillas es un:

```text
string
```

Un string es texto.

---

## 3.4 Resultado esperado

```text
Estoy aprendiendo Python con PGF
```

---

# 4. Cómo Ejecutar un Programa

## 4.1 Ejecutar directamente

En VS Code:

```text
Botón ▶ Run Python File
```

---

## 4.2 Ejecutar desde terminal

Abrir terminal:

```text
Terminal → New Terminal
```

Ejecutar:

```bash
python scripts/primer_programa.py
```

---

## 4.3 ¿Qué hace Python?

Python:

1. Lee el archivo
2. Interpreta línea por línea
3. Ejecuta instrucciones
4. Muestra resultados

---

# 5. Variables y Operaciones Matemáticas

## 5.1 Crear programa

Archivo:

```text
operaciones.py
```

---

## 5.2 Código completo

```python
# Variables
numero1 = 10
numero2 = 5

# Operaciones
suma = numero1 + numero2
resta = numero1 - numero2
multiplicacion = numero1 * numero2
division = numero1 / numero2

# Mostrar resultados
print("Suma:", suma)
print("Resta:", resta)
print("Multiplicación:", multiplicacion)
print("División:", division)
```

---

# 5.3 Explicación detallada

## Variables

```python
numero1 = 10
```

Se crea una variable llamada:

```text
numero1
```

que almacena:

```text
10
```

---

## Suma

```python
suma = numero1 + numero2
```

Python realiza:

```text
10 + 5
```

Resultado:

```text
15
```

---

## print()

```python
print("Suma:", suma)
```

Muestra:

```text
Suma: 15
```

---

# 6. Primer Programa con Datos

## Objetivo

Crear:

- Lista de autos
- Potencias
- Detectar máximo y mínimo
- Generar gráficos

---

# 6.1 Crear archivo

```text
autos_programa.py
```

---

# 6.2 Código completo

```python
# ==============================
# DATOS
# ==============================

autos = [
    "Toyota",
    "Mazda",
    "Ford",
    "BMW",
    "Audi",
    "Chevrolet",
    "Nissan",
    "Kia",
    "Hyundai",
    "Mercedes"
]

potencias = [
    120,
    150,
    200,
    250,
    230,
    180,
    160,
    140,
    170,
    300
]

# ==============================
# MAXIMO Y MINIMO
# ==============================

max_potencia = max(potencias)
min_potencia = min(potencias)

indice_max = potencias.index(max_potencia)
indice_min = potencias.index(min_potencia)

# ==============================
# RESULTADOS
# ==============================

print("Auto con mayor potencia:")
print(autos[indice_max], max_potencia)

print("Auto con menor potencia:")
print(autos[indice_min], min_potencia)
```

---

# 6.3 Explicación

## Listas

```python
autos = ["Toyota", "Mazda"]
```

Una lista permite almacenar múltiples datos.

---

## max()

```python
max(potencias)
```

Busca el valor máximo.

---

## min()

```python
min(potencias)
```

Busca el valor mínimo.

---

## index()

```python
potencias.index(max_potencia)
```

Busca la posición del valor.

---

# 7. Importancia de las Librerías

## ¿Qué es una librería?

Una librería es un conjunto de herramientas ya programadas.

Ejemplos:

| Librería | Función |
|---|---|
| pandas | Manejo de datos |
| matplotlib | Gráficos |
| numpy | Matemática avanzada |
| openpyxl | Lectura Excel |

---

## ¿Qué pasa si NO instalamos la librería?

Ejemplo:

```python
import pandas as pd
```

Si pandas NO está instalado:

```text
ModuleNotFoundError
```

Python indica:

```text
No encuentra la librería
```

---

# 7.1 Ejemplo del error

Programa:

```python
import pandas as pd
```

Resultado:

```text
ModuleNotFoundError: No module named 'pandas'
```

---

# 7.2 Cómo instalar librerías

Abrir terminal:

```bash
pip install pandas
```

---

## Instalar varias librerías

```bash
pip install pandas matplotlib openpyxl
```

---

# 7.3 Cómo usar la librería

```python
import pandas as pd
```

Significa:

```text
Importar pandas y usar alias pd
```

---

# 8. Primer Programa con Gráficos

## Objetivo

Graficar:

- Potencias
- Barras
- Dispersión

---

# 8.1 Código completo

```python
import matplotlib.pyplot as plt

# Datos
autos = [
    "Toyota",
    "Mazda",
    "Ford",
    "BMW",
    "Audi",
    "Chevrolet",
    "Nissan",
    "Kia",
    "Hyundai",
    "Mercedes"
]

potencias = [120,150,200,250,230,180,160,140,170,300]

# ==============================
# GRAFICO BARRAS
# ==============================

plt.figure(figsize=(10,5))

plt.bar(autos, potencias)

plt.title("Potencia de Autos")
plt.xlabel("Marca")
plt.ylabel("HP")

plt.xticks(rotation=45)

plt.show()
```

---

# 8.2 Explicación

## matplotlib

Librería para gráficos.

---

## plt.figure()

Crea una figura.

---

## plt.bar()

Genera gráfico de barras.

---

## plt.show()

Muestra gráfico.

---

# 8.3 Gráfico de Dispersión

```python
import matplotlib.pyplot as plt

autos = [
    "Toyota",
    "Mazda",
    "Ford",
    "BMW",
    "Audi",
    "Chevrolet",
    "Nissan",
    "Kia",
    "Hyundai",
    "Mercedes"
]

potencias = [120,150,200,250,230,180,160,140,170,300]

plt.figure(figsize=(10,5))

plt.scatter(autos, potencias)

plt.title("Dispersión Potencia")
plt.xlabel("Marca")
plt.ylabel("HP")

plt.xticks(rotation=45)

plt.show()
```

---

# 9. Crear un CSV en VS Code

## 9.1 Crear archivo

En carpeta data:

```text
autos.csv
```

---

# 9.2 Escribir datos

```csv
Marca,Potencia
Toyota,120
Mazda,150
Ford,200
BMW,250
Audi,230
Chevrolet,180
Nissan,160
Kia,140
Hyundai,170
Mercedes,300
```

---

# 10. Leer CSV con Python

## 10.1 Código completo

```python
import pandas as pd
import matplotlib.pyplot as plt

# Leer CSV

df = pd.read_csv('data/autos.csv')

# Mostrar datos
print(df)

# Mayor potencia
maximo = df['Potencia'].max()
minimo = df['Potencia'].min()

# Auto mayor potencia
auto_max = df[df['Potencia'] == maximo]

# Auto menor potencia
auto_min = df[df['Potencia'] == minimo]

print(auto_max)
print(auto_min)

# Gráfico barras
plt.figure(figsize=(10,5))

plt.bar(df['Marca'], df['Potencia'])

plt.title('Potencia Autos')
plt.xlabel('Marca')
plt.ylabel('HP')

plt.xticks(rotation=45)

plt.show()
```

---

# 10.2 Explicación

## pd.read_csv()

Lee archivos CSV.

---

## df

Significa:

```text
DataFrame
```

Es una tabla de datos.

---

## df['Potencia']

Selecciona columna.

---

# 11. Trabajando con Excel

## 11.1 Crear Excel

En carpeta data:

```text
autos.xlsx
```

Crear columnas:

| Marca | Potencia |
|---|---|
| Toyota | 120 |
| Mazda | 150 |
| Ford | 200 |

etc.

---

# 11.2 Programa Excel

```python
import pandas as pd
import matplotlib.pyplot as plt

# Leer Excel

df = pd.read_excel('data/autos.xlsx')

# Mostrar datos
print(df)

# Estadística
maximo = df['Potencia'].max()
minimo = df['Potencia'].min()

print('Mayor potencia:')
print(maximo)

print('Menor potencia:')
print(minimo)

# Grafico barras
plt.figure(figsize=(10,5))

plt.bar(df['Marca'], df['Potencia'])

plt.title('Potencia Autos desde Excel')
plt.xlabel('Marca')
plt.ylabel('HP')

plt.xticks(rotation=45)

plt.show()
```

---

# 11.3 Librería openpyxl

Para leer Excel:

```bash
pip install openpyxl
```

---

# 12. Diferencia entre CSV y Excel

| CSV | Excel |
|---|---|
| Más simple | Más avanzado |
| Menor tamaño | Más pesado |
| Solo texto | Formato completo |
| Muy rápido | Más flexible |

---

# 13. Buenas Prácticas

## Organización

```text
✔ Separar data/scripts/outputs
✔ Nombrar archivos claramente
✔ Guardar gráficos
✔ Comentar código
```

---

## Comentarios

```python
# Esto es un comentario
```

Los comentarios ayudan a entender el programa.

---

# 14. Próximos Pasos Recomendados

Después de dominar esto:

```text
✔ Funciones
✔ Ciclos
✔ Condicionales
✔ Librerías científicas
✔ Automatización
✔ Bases de datos
✔ IA
✔ Electrónica con Python
✔ Arduino + Python
✔ Visualización avanzada
```

---

# 15. Conclusión

Python permite comenzar desde programas simples y evolucionar rápidamente hacia proyectos profesionales.

Las claves iniciales son:

```text
✔ Entender variables
✔ Comprender estructuras
✔ Aprender librerías
✔ Organizar proyectos
✔ Practicar constantemente
```

Con estas bases ya es posible:

- Leer datos
- Graficar
- Analizar información
- Automatizar tareas
- Construir proyectos reales

---

# Fin del Manual

## Aprendiendo algo de Python con PGF

