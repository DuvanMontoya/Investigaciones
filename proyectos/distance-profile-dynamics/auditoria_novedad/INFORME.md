# Auditoría bibliográfica y propuesta experimental

**Fecha:** 10 de octubre de 2026. **Estado:** exploración, no revisión bibliográfica exhaustiva ni artículo sometido a pares.

## Objeto matemático

Para una disimilitud simétrica de orden n≥3 con diagonal nula:

O(D)_ij = [sum_{k≠i,j}|D_ik-D_jk|]/(n-2), para i≠j, con diagonal cero.

El objeto pertenece principalmente a geometría métrica finita y sistemas dinámicos no lineales; como aplicación directa, permite medir similitud *alineada* de perfiles relacionales (gemelos métricos). No equivale a detectar equivalencia automórfica general.

## Antecedentes primarios comprobados

1. McQuitty y Clark (1968), *Clusters from Iterative, Intercolumnar Correlational Analysis*, Educational and Psychological Measurement 28:211–238. Recalcula correlaciones de perfiles de manera iterada. DOI: https://doi.org/10.1177/001316446802800201
2. Dubnov, El-Yaniv, Gdalyahu, Schneidman, Tishby y Yona (2002), *A New Nonparametric Pairwise Clustering Algorithm Based on Iterative Estimation of Distance Profiles*, Machine Learning 47:35–61. Introduce normalizaciones de perfiles y medidas como Jensen–Shannon; obtiene empíricamente biparticiones. Formulación diferente de O. DOI: https://doi.org/10.1023/A:1013631728342 ; texto disponible: https://www.weizmann.ac.il/brain-sciences/labs/schneidman/sites/neurobiology.labs.schneidman/files/publications/Dubnov-El-Yaniv-Gdalyahu-Schneidman-Tishby-Yona-02.pdf
3. Jin, Lee y Hong (2011), RoleSim: https://arxiv.org/abs/1102.3937 — similitud iterativa de roles de nodos, con axiomas.
4. Henderson et al. (2012), RolX: https://research.google/pubs/rolx-structural-role-extraction-mining-in-large-graphs/ — roles estructurales no supervisados.
5. Donnat et al. (2018), GraphWave: https://snap.stanford.edu/graphwave/ — aprendizaje de papeles estructurales en redes.
6. Mémoli, Smith y Wan (2019), Wasserstein transform: https://proceedings.mlr.press/v97/memoli19a.html — transformación estable de distancias.
7. Dubey, Chen y Müller (2024), Annals of Statistics: https://doi.org/10.1214/24-AOS2368 — estadística de perfiles de distancia, en particular distribuciones de distancia y transportes Wasserstein.
8. Dubey y Zheng (2023 preprint), Change Point Detection for Random Objects using Distance Profiles: https://arxiv.org/abs/2311.16025 — cambios de régimen basados en perfiles.

**Juicio bibliográfico:** la idea general no es inédita. No se localizó la fórmula exacta O en esta búsqueda, pero la ausencia en búsqueda no demuestra novedad. Es obligatorio comparar también MathSciNet y zbMATH.

## Identidad clave y comparación de órbitas

Defínase P(D)_ij = sum_k |D_ik-D_jk|/n. Entonces

P(D) = ((n-2)/n) O(D) + (2/n) D.

Los puntos fijos de O y P coinciden sobre las pseudométricas; sin embargo las cuencas de atracción pueden diferir. Para la métrica de distancias geodésicas del ciclo C4:

D = [[0,1,2,1],[1,0,1,2],[2,1,0,1],[1,2,1,0]].

O(D) es la métrica binaria fija con clases {0,2} y {1,3}. P(D) es equilátera de lado 1; después cada P reduce su lado a la mitad, y el límite es 0. Ninguna de estas dos observaciones acredita originalidad del mecanismo en general.

## Aplicación propuesta: recuperación certificada de gemelos métricos

Sea D* la matriz ideal y supóngase que la matriz medida D cumple ||D−D*||∞≤η. La Lipschitzidad de O implica ||O(D)−O(D*)||∞≤2η. Para pares ideales gemelos O(D*)ij=0, sus valores medidos no exceden 2η; para pares no gemelos con una brecha ideal Δ>0, O(D)ij≥Δ−2η. Si Δ>4η, existe un umbral que separa ambas clases de manera garantizada.

También se pueden utilizar intervalos observados L≤D≤U para construir, par por par, las cotas inferiores y superiores de O(D)_ij sumando las cotas de cada término:

lower(i,j;k)=max(0,L_ik−U_jk,L_jk−U_ik)
upper(i,j;k)=max(|L_ik−U_jk|,|U_ik−L_jk|), k distinto de i,j.

**Resultado del piloto:** en C4, con intervalos [D*ij−η,D*ij+η], las cotas para pares gemelos tienen extremo superior 2η y para pares no gemelos, extremo inferior 1−2η. Certificado de separación para η<0,25. A η=0,20, los intervalos son [0,0,40] y [0,60,1,40] en las distancias transformadas. Se comprobaron numéricamente 10.000 perturbaciones aleatorias contra las cotas, sin violaciones. La garantía es algebraica, no inferida de esta simulación.

**Importante:** dos vértices opuestos de C4 son gemelos métricos, pero los cuatro vértices son automórficamente equivalentes. El detector NO identifica automáticamente todos los nodos con el mismo papel de red. La recuperación exacta de gemelos es un problema conocido; el método propuesto compite con algoritmos más baratos si la red está explícita. Su interés principal sería cuando se posee una matriz incierta de relaciones, no un grafo limpio.

## Preguntas nuevas que justifican trabajo adicional

- ¿Qué tipos de perturbaciones, pérdidas y ruido permiten certificar una partición sin conocer la matriz ideal?
- ¿Puede construirse una versión que utilice anclas escasas sin perder la propiedad de pseudométrica ni los certificados de separación?
- Para T_α(D)=(1−α)D+αO(D), ¿cómo dependen de α las cuencas de atracción y las transiciones entre particiones, especialmente para n=4 y n≥5?
- ¿Qué calidad de agrupación se obtiene frente a RoleSim, RolX, GraphWave, métodos espectrales y métodos de gemelos métricos? No basta con comparar K-Means.
- ¿Puede detectarse anomalía relacional en matrices con error por intervalos con tasas de falsos positivos controladas?

**Protocolo de validación:** preregistrar hipótesis, conjuntos de datos con verdaderas equivalencias, niveles de incertidumbre, baselines, coste, resultados negativos, y evaluación con conjuntos no utilizados durante la calibración. La propuesta es una agenda de investigación, no una aplicación novedosa ya demostrada.

## Material de comprobación

`demo_certificacion.py`: reproduce C4, O versus P, certificado de intervalos con cuatro niveles de error y 10.000 matrices aleatorias. Dependencia numpy. Ejecutar `python demo_certificacion.py`.
