# Operador dinámico de perfiles de distancia — estudio reproducible v0.2

**Fecha:** 9 de octubre de 2026. **Estado:** investigación matemática y experimental exploratoria; **NO es un artículo aprobado ni una innovación patentada**. Fuentes y datos públicos + ejemplos sintéticos. Resultados comparativos con hiperparámetros fijos, no ajustados óptimamente.

## Resumen

El operador \(\mathcal O_n(D)_{ij}=\frac1{n-2}\sum_{k\notin\{i,j\}}|D_{ik}-D_{jk}|\) convierte disimilitudes simétricas huecas en una pseudométrica y, para métricas iniciales, produce sucesiones decrecientes. Estudiamos sus propiedades matemáticas, una versión anclada de convergencia garantizada, combinaciones multiescala y la posibilidad de usar \(\mathcal O^t(D)\) en agrupamientos.

### Hallazgos verificables

- **62 pruebas unitarias y de propiedades** superadas; más de 5 millones de muestras especiales para el lema \(3+1\) y centenares de corridas de agrupamiento.
- **Lema óptimo verificado con certificados racionales exactos** para la dinámica local de cuatro puntos del tipo `3+1`: \(Y_{t+3}\le Y_t/2\). Hay 2.556 certificados y un comprobador que solo usa la biblioteca estándar de Python.
- **Invariancia algebraica** bajo adición de una constante uniforme fuera de la diagonal: \(\mathcal O(D+c(J-I))=\mathcal O(D)\).
- **Variante anclada** \(R_{t+1}=(1-\lambda)D_0+\lambda\mathcal O(R_t)\) con convergencia garantizada para \(0\le\lambda<1/2\), y cotas de estabilidad explícitas.
- **Rendimiento:** `scipy.spatial.distance.pdist` sustituye la construcción de tensor \(n\times n\times n\), reduciendo memoria auxiliar de \(O(n^3)\) a \(O(n^2)\), sin modificar la operación matemática.
- **Agrupamiento:** encontramos mejoras en algunos datos sintéticos, pero en otros la transformación es inferior a algoritmos clásicos. *No hay prueba de superioridad general.*

### Estructura del proyecto

```
distprofile/core.py                     Implementación principal y variantes
experiments/benchmark.py               7 escenarios x 30 semillas y 4 datasets reales
experiments/stress_tests.py            Ruido, anomalías, duplicaciones, invariancia
experiments/circulos_frontera.py       6 relaciones de radios x 5 ruidos x 20 semillas
experiments/clasificacion_knn.py       Clasificación transductiva, 5x5 folds
experiments/optimizar_contraccion.py   5 millones + optimización de q
experiments/generar_certificado_exacto.py    Calcula certificados LP racionales
experiments/verificar_certificado_exacto.py  Verificador independiente de racionales
experiments/performance.py             Benchmarks de implementación
experiments/fuzz_operador.py            22.500 ensayos aleatorios de invariantes
experiments/graficos.py                Figuras desde los JSON
experiments/crear_notebook.py          Generación y ejecución del cuaderno
manuscrito_preliminar_arxiv.tex/pdf     Preprint matemático de 4 páginas, por revisar
notas/teoremas_verificados.md          Resultados matemáticos y justificación
resultados/*.json                      Todas las cifras y certificados
figuras/*.png                          Figuras generadas desde datos reales
cuaderno_experimentos.ipynb            Notebook ejecutado para leer los resultados
tests/test_core.py                     Pruebas automatizadas
```

## Reproducir

Recomendación: Python 3.11 o superior y entorno virtual. Las pruebas actuales se ejecutaron con Python 3.13.5.

```bash
python -m pip install -r requirements.txt
python -m pytest -q
python -m experiments.verificar_certificado_exacto
python -m experiments.benchmark --seeds 30 --n 120
python -m experiments.stress_tests
python -m experiments.circulos_frontera
python -m experiments.clasificacion_knn
python -m experiments.performance
python -m experiments.fuzz_operador
python -m experiments.graficos
```

Si se desea recrear los certificados, ejecutar `python -m experiments.generar_certificado_exacto` antes del verificador. Éste exige SciPy **solo para generarlos**, no para verificar los archivos existentes.

## Límites experimentales

1. Se utiliza el número verdadero de clases `K` para todas las comparaciones de ARI con clustering jerárquico, K-Means y espectral. Esta es una evaluación con **K oráculo**, no descubrimiento automático de grupos.
2. Las etiquetas reales jamás intervienen en el cálculo de las distancias ni en la selección de iteraciones, que se fijaron antes de medir los resultados. Se incluye una exploración limitada de elección de K por silueta.
3. El método es transductivo. La matriz cambia al añadir/retirar observaciones, incluso duplicadas; no se ha diseñado una extensión *out-of-sample*.
4. El método de agrupamiento se compara con baselines deliberadamente sencillos; no se realiza ajuste de parámetros equivalente en todas las técnicas. Los datasets sintéticos incluyen configuraciones deliberadamente favorables y adversas.
5. Los intervalos de la exploración de agrupamiento son intervalos bootstrap para **diferencias pareadas entre semillas**, no una garantía frecuentista universal ni corrección por comparaciones múltiples.
6. Los valores positivos de iteraciones finitas **no** prueban un límite no nulo. Usar coma flotante puede crear ceros artificiales en dinámicas tipo Euclides.
7. Aún se necesita revisión bibliográfica exhaustiva y auditoría independiente de las demostraciones para valorar publicación científica.

## Orientación científica

Se recomienda separar un artículo de matemáticas centrado en teoría del operador (incluido el certificado de `3+1`) de un segundo trabajo aplicado solo si los ensayos confirman una ventaja práctica reproducible. La distancia basada en divisores es un proyecto independiente.

Antecedentes para revisar: Coifman y Lafon (2006), *Diffusion Maps* (doi:10.1016/j.acha.2006.04.006); Jin et al. (2014), *Scalable and Axiomatic Ranking of Network Role Similarity* (doi:10.1145/2518176), y la literatura de embeddings de perfiles de distancia y similitud estructural. Estos antecedentes no prueban que nuestro operador exacto sea nuevo.
