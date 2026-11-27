# Estado de la investigación — análisis computacional v0.2

**Fecha del experimento:** 9 de octubre de 2026.

## Afirmaciones con mejor respaldo

1. **Operador matemático:** transforma cualquier disimilitud simétrica hueca en una pseudométrica; es decreciente sobre pseudométricas, invariante al añadir una constante uniforme a las distancias fuera de la diagonal y es 2-Lipschitz en norma del máximo. Existen demostraciones en `notas/teoremas_verificados.md` y pruebas automatizadas.
2. **Mejora teórica efectiva:** en el régimen local de un punto aislado y tres agrupados (cuatro puntos), la energía interna cumple `Y_(t+3) <= Y_t/2`. Se ha generado y verificado un certificado racional exacto de 2.556 hojas. Los dos extremos conocidos alcanzan la igualdad; el coeficiente es óptimo para esa dinámica local. El verificador independiente solamente utiliza `fractions`, `json` e `itertools` de Python.
3. **Variante matemática anclada:** `R_(t+1)=(1-lambda)D0+lambda O(R_t)` para `0<=lambda<1/2` es contractiva y conserva una métrica estricta, con una cota de error a posteriori. Es una extensión teórica útil, pero no resultó uniformemente mejor para agrupar.
4. **Optimización del código:** SciPy `pdist(..., metric='cityblock')` usa memoria `O(n²)`, evitando un tensor cúbico, y una implementación con Numba ofrece resultados consistentes. Se corrigió el desbordamiento de sumas intermedias para escalas numéricas extremas.

## Magnitud de las comprobaciones

- **62 pruebas automatizadas:** propiedades de la métrica, fórmulas equivalentes, simetrías, invariancia, homogeneidad, pseudometricidad, estabilidad de la versión anclada, estrés con magnitudes de `1e-300` a `1e307`, ejemplos analíticos y detección de alteraciones en certificados.
- **22.500 matrices aleatorias** adicionales auditadas (10.000 disimilitudes, 10.000 métricas, 2.500 casi equiláteras).
- **5.000.000 configuraciones** para explorar la cota de contracción de tres pasos, además de optimización numérica y certificados racionales exactos.
- **210 datasets sintéticos** en el experimento de referencia (siete escenarios, 30 semillas), más cuatro datasets reales; **600 datasets sintéticos** en la cuadrícula de relación de radios por ruido; otros centenares de pruebas de tamaño muestral, duplicación, valores atípicos y clasificación KNN.

## Resultados reales y limitaciones

| Caso | ARI jerárquico original | ARI después de O² | Comparación clásica |
|---|---:|---:|---:|
| Dos nubes sintéticas (30 semillas) | 0.322 | 0.398 | Espectral-10: 0.982 |
| Tres nubes sintéticas (30 semillas) | 0.975 | 0.977 | Espectral-10: 0.987 |
| Círculos concéntricos difíciles (factor 0.46) | 0.006 | 0.085 | Espectral-10: 0.028; espectral-5 cambia considerablemente |
| Dos lunas sintéticas (30 semillas) | 0.577 | 0.487 | Espectral-10: 0.606 |
| Elipses sintéticas (30 semillas) | 0.650 | 0.538 | Espectral-10: 0.773 |
| Wine | −0.005 | 0.435 | Espectral-10: 0.880 |
| Dígitos 0 a 4 | 0.003 | 0.004 | Espectral-10: 0.889 |

ARI: índice de Rand ajustado; 1 indica concordancia perfecta. Las configuraciones se evaluaron con `K` conocido a partir de las etiquetas reales: esto sirve para comparar agrupaciones, **no** demuestra que el operador descubra automáticamente cuántos grupos existen.

Una prueba adicional con círculos concéntricos mostró que O² obtiene ARI 1.00 en 20/20 semillas con factor de radios 0.40 y ruido 0.035, pero el ARI medio baja a 0.135 al cambiar el factor a 0.46. No debe presentarse el resultado de círculos como una ventaja incondicional.

La contaminación con solo 5 % de valores atípicos puede provocar colapsos de las particiones producidas por agrupamiento jerárquico de dos grupos, incluso después de transformar las distancias. Duplicar un punto cambia las distancias entre otros puntos; la metodología es dependiente de la muestra y transductiva.

KNN transductivo en validación cruzada tampoco mostró una mejora consistente. En Iris: 0.944 con distancias originales frente a 0.917 con O² (k=3). En dígitos 0–4: 0.985 frente a 0.871.

## Interpretación y recomendación

**Sí justifica continuar como investigación matemática.** El certificado de contracción óptima y las propiedades estructurales son resultados precisos y replicables.

**No justifica anunciar todavía un algoritmo de clasificación superior.** La evidencia es mixta, hay sensibilidad geométrica y se requiere mejor selección de grupos, validación inductiva, baselines ajustados de forma comparable y pruebas con mayor escala.

**No enviar todavía a arXiv.** Antes debe haber auditoría externa del certificado, verificación de originalidad bibliográfica y revisión cuidadosa del borrador matemático en inglés. `manuscrito_preliminar_arxiv.pdf` es un preprint de trabajo de cuatro páginas y conserva explícitamente esta advertencia. El depósito en arXiv no equivale a una revisión por pares.

La distancia de solapamiento divisorial se conserva en un módulo experimental separado, no como una parte demostrada del mismo método de clasificación.
