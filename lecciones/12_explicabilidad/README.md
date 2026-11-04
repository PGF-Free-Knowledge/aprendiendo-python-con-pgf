# Lección 12 · Explicar un modelo

**Objetivo:** Explicar qué variables usa un modelo y cómo cambia su predicción, con importancia por permutación y dependencia parcial.

**Proyecto asociado:** Tesis Oil Malal. Es la misma idea de IA explicable (SHAP) aplicada en el portafolio de gestión energética.

## Paso a paso

1. Abre VS Code en la carpeta del repositorio `aprendiendo-python-con-pgf`.
2. Abre la terminal integrada: menú **Terminal → New Terminal**.
3. Abre el archivo [`importancia_variables.py`](importancia_variables.py) y léelo junto con la explicación de abajo.
4. Escribe en la terminal exactamente este comando y presiona **Enter**:

```bash
python lecciones/12_explicabilidad/importancia_variables.py
```

5. Compara lo que aparece en tu terminal con el **resultado esperado**.

## Qué hace el código

- **Importancia por permutación:** se desordena una variable y se mide cuánto empeora el modelo. Si empeora mucho, esa variable es importante.
- `n_repeats=50` repite el desorden 50 veces para obtener un promedio y su variación (±).
- **Dependencia parcial:** se varía la producción manteniendo lo demás, y se grafica la predicción promedio.
- El gráfico muestra que el consumo predicho sube con la producción, en escalones, porque el modelo está hecho de árboles.

## Resultado esperado

```text
Importancia por permutación (aumento del error al desordenar):
  produccion_m3  1.452 ± 0.287
  mes_num        0.027 ± 0.007

Gráfico guardado en: lecciones/12_explicabilidad/salidas/dependencia_parcial.png
```

![dependencia_parcial](salidas/dependencia_parcial.png)

## Qué aprendimos

Explicar un modelo permite verificar que use las variables con sentido físico. Estas técnicas indican cómo el modelo usa cada variable, no prueban causalidad por sí solas.

## Ejercicio

Instala `shap` (`pip install shap`) y calcula `shap.TreeExplainer(modelo).shap_values(X)` para comparar con la importancia por permutación.
