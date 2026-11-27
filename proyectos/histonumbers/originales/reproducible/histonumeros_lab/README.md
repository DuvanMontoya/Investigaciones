# Laboratorio de Aritmética Genealógica — experimento reproducible

## Objetivo

Probar si la fragilidad de primer orden predice el error de evaluación mejor que la complejidad del árbol, y estudiar si la pseudodistancia d_mu agrupa linajes numéricamente similares.

Todos los linajes son equivalentes a `f(x)=x²−1` en aritmética exacta. Las reescrituras han sido construidas para conservar la identidad racional. Hay familias de cálculo directo, factorización, cancelación con constantes y reescrituras algebraicas adicionales.

## Ejecución

```bash
python -m pip install -r requirements.txt
python -m pytest -q
python demo_basico.py
python experimento.py --n 10000 --seed 2026 --clusters 6 --out resultados
```

Para ejecución breve: `python experimento.py --n 300 --seed 2026 --out prueba`.

## Definiciones

Un `H` es un árbol etiquetado con hojas variables o constantes y operadores binarios. Las expresiones son **estructuralmente** diferentes aunque puedan representar el mismo valor o función.

- **Complejidad** `E(G)`: número de nodos, incluidas hojas.
- **Sensibilidad absoluta** `S_k`: derivada de la salida respecto de un error aditivo inyectado en el resultado del nodo `k`, con todas las operaciones aritméticas ideales.
- **Fragilidad relativa local** `R(G,x)=u Σ_k |S_k(x) z_k(x)|`, `u=2^-53`, donde la suma recorre operaciones redondeadas. Se estima mediante evaluación hacia delante con `longdouble` y propagación de adjuntos hacia atrás. **Es un indicador lineal de primer orden, no un límite estricto**.
- **Pseudodistancia** `d_mu(G_i,G_j)=[(1/m) Σ_l (fl(G_i,x_l)−fl(G_j,x_l))²]^1/2` con distribución empírica uniforme sobre las entradas de entrenamiento.
- **Error real**: RMS de la diferencia entre evaluación `float64` del árbol y la evaluación de referencia de `f` con precisión ampliada. Se usa una familia separada de entradas para validar.
- **Distancia a un ancla**: `d_mu(G, (x−1)(x+1))`, calculada solo con evaluaciones `float64` y sin el oráculo exacto; contrastada con los errores en puntos nuevos.

El clustering usa `MiniBatchKMeans` en vectores de **errores de entrenamiento**, que son una traslación común de las evaluaciones, y por tanto preservan todas las distancias euclidianas entre pares de historias. No se construye una matriz d_mu de 10000×10000; se agrupa directamente en el espacio euclidiano de evaluaciones.

## Límites interpretativos

- Los árboles calculan la **misma función matemática**, no un valor fijo. El comportamiento depende de x y del modelo de punto flotante.
- Una gran `R` puede ser una cota demasiado conservadora del error observable. La correlación no demuestra optimalidad ni novedad teórica.
- Una pseudodistancia entre resultados `float64` no distingue linajes diferentes que producen exactamente los mismos resultados numéricos sobre los puntos elegidos.
- Herbie y Odyssey ya exploran reescrituras numéricas, errores locales y alternativas equivalentes. Requiere comparación directa con esas técnicas para defender originalidad.
- La minimización sin límites sobre la constante literal es trivial: la hoja que contiene v tiene un nodo. Una teoría de formas normales interesantes necesitará un conjunto de generadores, restricciones o función de coste.
- En C/NumPy `longdouble` puede depender del hardware. Para rigor absoluto, usar aritmética de intervalos o cotas certificadas de redondeo.

## Salidas

- `resultados/resumen.json`: correlaciones, estadísticas y resultados de agrupación.
- `resultados/linajes.csv.gz`: 10.000 filas, un árbol por fila; expresiones completas y métricas (incluida la distancia al ancla).
- `resultados/fragilidad_vs_error.png`: la fragilidad y el error en entradas de test.
- `resultados/nodos_vs_error.png`: control de tamaño de árbol y error.
- `resultados/clusters_error_test.png`: distribución del error externo por grupo.
- `resultados/puntos_{entrenamiento,test}.txt`: entradas para reproducción.

## Resultados concretos (semilla 2026)

En 10.000 historias: correlación Spearman de `R(G)` frente al error en entradas nuevas = **0.9697**; tamaño `E(G)` = **0.1356**; distancia al linaje de referencia = **0.9769**. Los AUC para detectar el quintil de mayor error fueron, respectivamente, **0.9877**, **0.5384**, **0.9949**. Esta comparación es contra una base trivial (tamaño), no contra análisis numérico avanzado.

Se repitió con semillas 2027 y 2028; los datos completos están en las carpetas `replicacion_2027` y `replicacion_2028`.

La asociación fuerte era esperable por los métodos clásicos de error relativo con cancelación, por lo que no es evidencia suficiente de un descubrimiento novedoso.

## Validación adicional necesaria

Replicar en diversas arquitecturas, comparar R con predictores estándar de análisis de error, evaluar precisión exacta con MPFR y usar bases externas como FPBench para extrapolar más allá de esta familia de expresiones.
