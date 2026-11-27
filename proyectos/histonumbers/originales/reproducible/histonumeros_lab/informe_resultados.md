# Histonúmeros: experimento 1 — informe reproducible

**Fecha:** 12 de octubre de 2026  
**Pregunta:** ¿Pueden las propiedades de los árboles de cálculo predecir estabilidad numérica y agrupar procedimientos equivalentes?

## Resultado resumido

**Sí, dentro de una prueba sintética de `x²−1`.** La fragilidad de primer orden y la distancia a un linaje de referencia predicen el orden relativo de los errores mucho mejor que contar nodos. No hay base todavía para afirmar una nueva teoría del error, porque la fragilidad de primer orden es un método conocido y la distancia RMS es una pseudométrica estándar.

### Experimento

- **10.000** árboles distintos por semilla, tres semillas (30.000 programas generados en total).
- **88 entradas** de entrenamiento y **88 entradas** de prueba por semilla, con valores próximos a ±1 y valores dispersos entre −3 y 3.
- **Verificación racional:** en cada ejecución, los 10.000 árboles se evaluaron exactamente en tres puntos racionales, sin fallos. Por construcción, todas las reglas generadoras preservan simbólicamente `x²−1`.
- Modelo de ejecución: **float64**. Predicción de fragilidad calculada con derivadas adjuntas y valores de referencia en **longdouble**.
- Se usaron **6 grupos** de `MiniBatchKMeans` sobre vectores de errores en entrenamiento; restar el mismo valor de referencia a todos los linajes preserva la distancia euclídea entre ellos.

### Resultados

Correlación de **Spearman con el error RMS en entradas nuevas**:

| Predictor | 2026 | 2027 | 2028 |
|---|---:|---:|---:|
| Tamaño `E(G)` | 0.1356 | 0.1483 | 0.1565 |
| Fragilidad `R(G)` | **0.9697** | **0.9746** | **0.9770** |
| Distancia `d_mu(G,G*)` | **0.9769** | **0.9809** | **0.9980** |

AUC para identificar el quintil de mayor error:

| Predictor | 2026 | 2027 | 2028 |
|---|---:|---:|---:|
| Tamaño | 0.5384 | 0.5416 | 0.5277 |
| Fragilidad | 0.9877 | 0.9960 | 0.9965 |
| Distancia al ancla | 0.9949 | 0.9999 | 0.9997 |

El ejemplo individual con tamaño estructural de **9 nodos** contiene casos con error RMS desde ~`7.7e−17` hasta ~`4.9e−2`. Por tanto, la cantidad de nodos no es un sustituto razonable para evaluar estabilidad.

Los **6 conglomerados** en la semilla 2026 capturaron diferencias considerables en el error externo (`eta² ≈ 0.403` sobre `log10(error+1e−30)`), pero **no constituyen seis clases universales**: un grupo reunió 8.598 de los 10.000 linajes. Es una separación parcial, no una taxonomía consolidada.

## Matemática usada

Para cada nodo aritmético `k` de un árbol `G`, sea `z_k(x)` su resultado ideal y sea `S_k(x)` la derivada del resultado total cuando perturbamos aditivamente ese nodo.

\[
R(G,x)=2^{-53}\sum_{k\in\operatorname{Op}(G)}|S_k(x)z_k(x)|.
\]

Este índice modela errores relativos locales. Un error aditivo en `(10^16+1)` se transmite a la salida con derivada igual a **1**; lo que tiene magnitud del orden de `10^16` es el factor de error relativo `S_k z_k`. Confundir los dos produciría conclusiones matemáticas equivocadas.

Con distribución empírica `μ` en las entradas, definimos:

\[
d_{\mu}(G_1,G_2)=\big\|\operatorname{fl}(G_1)-\operatorname{fl}(G_2)\big\|_{L^2(\mu)}.
\]

La función cumple simetría y desigualdad triangular, pero distintos árboles pueden evaluar igual en todos los puntos escogidos. Es una **pseudométrica**, no una métrica estricta sobre árboles. Produce una métrica en las clases de equivalencia de evaluaciones indistinguibles.

Sea la función exacta `f` y `e_μ(G)=||fl(G)-f||_{L²(μ)}`. Por desigualdad triangular:

\[
|e_{\mu}(G_1)-e_{\mu}(G_2)|\le d_\mu(G_1,G_2)\le e_\mu(G_1)+e_\mu(G_2).
\]

En particular, para un árbol ancla certificado `G*`:

\[
e_\mu(G)\le d_\mu(G,G_*)+e_\mu(G_*).
\]

Esta es una aplicación conocida de la desigualdad triangular. No implica que el error en otras distribuciones esté controlado, ni que un ancla arbitraria sea fiable.

## Interpretación y límites

1. **Resultado positivo:** en esta familia de ejemplos, `R(G)` y `d_mu(G,G*)` predicen errores que el número de nodos no detecta.
2. **Ausencia de novedad demostrada:** análisis de propagación de redondeo mediante derivadas, errores locales y reescritura de expresiones son áreas consolidadas. Referencias: [Herbie](https://herbie.uwplse.org/), [Odyssey](https://herbie-fp.github.io/odyssey/).
3. **Cuidado con la generalización:** solo se probaron transformaciones de `x²−1`; la correlación entre predictores y error puede disminuir en otros dominios, operaciones transcendentes, matrices o algoritmos iterativos.
4. **Las cotas son de primer orden:** `R` no es cota certificada global y `longdouble` no sustituye intervalos matemáticamente rigurosos.
5. **Forma normal mínima:** si se permite una hoja literal `v` para cualquier valor, el mínimo de `E(G)` es el árbol trivial de un solo nodo; demostrar la existencia de un mínimo así no es un teorema profundo. Hace falta restringir gramática, constantes disponibles y coste.

## Próxima prueba científicamente relevante

Comparar en **FPBench** y otras familias funcionales el poder predictivo y el coste de los modelos genealógicos frente a análisis de error establecidos; introducir perturbaciones correlacionadas y validar límites certificados. Publicación y novedad dependerán de una mejora demostrada sobre esos métodos, no solo del éxito del prototipo.

## Reproducción

```
python -m pip install -r requirements.txt
python -m pytest -q
python experimento.py --n 10000 --seed 2026 --out resultados
```

Los resultados completos de cada ejecución se encuentran en `resultados/`, `replicacion_2027/`, `replicacion_2028/`.
