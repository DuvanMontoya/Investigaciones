# Firma dinámica de distancias en 66 redes alimentarias reales

**Fecha de corte: 2026-10-10 · Estudio exploratorio reproducible**

## Veredicto

La firma iterada del operador de perfiles de distancias **no mejoró** la predicción fuera de muestra de indicadores ambientales **medidos** (proporción de suelo gris y NO₂) en 54 redes tróficas de Zurich; las agrupaciones no mostraron separación convincente según urbanización. Sí hubo reducciones de error en tres **simulaciones** de eliminación de especies sobre los grafos originales, pero esto no implica mejor predicción de la estabilidad observada de ecosistemas. Un pequeño control independiente con 12 redes AquaNet mostró una ventaja frágil: positiva al excluir una red y negativa al dejar fuera un hábitat completo. No es correcto anunciar un descubrimiento ecológico ni una nueva clasificación de especies.

## Archivos

- `informe_cientifico.pdf`: informe español ilustrado y redactado para auditoría.
- `notebooks/estudio_redes_reales_ejecutado.ipynb`: cuaderno Python ejecutado y autocontenido a partir de datos derivados.
- `notebooks/informe_cuaderno.html`: exportación para leer sin instalar Python.
- `data/metricas_54_sitios.csv`: las 54 firmas y descriptores (datos derivados de fuente primaria, float32).
- `data/aquanet_12_redes.csv`: 12 redes de alimentación reales (GraphML) con SHA de cada grafo.
- `data/fragilidad_escenarios_54.csv`: resultados derivados de dos simulaciones complementarias (adaptativa y aleatoria).
- `data/feature_payload.b64`: copia compacta auditable de la tabla 54x24.
- `data/provenance.json`: DOI, enlaces públicos y SHA de las fuentes originales.
- `src/convert_features.py`: restaura la tabla derivada desde el snapshot.
- `src/extract_from_github.py`: reobtiene las **cuatro fuentes originales** desde SHA GitHub y reconstruye las 54 redes y sus firmas. Requiere Internet; verifica integridad de cada blob SHA1 Git y 54/54 conteos de los autores.
- `src/test_operator.py`: 480 matrices métricas aleatorias con comparación contra fórmula independiente y pruebas de invariantes.
- `src/benchmark.py`: comparaciones 5x25 pliegues / Ridge alpha 30 y bootstrap por sitio.
- `src/compare_external.py`: prueba externa AquaNet leave-one-network-out y leave-one-habitat-out.
- `src/fragility_alternatives.py`: otros dos objetivos **simulados**, con IC 95% bootstrap.
- `src/sensitivity.py`: sensibilidad a regularización, **no selección optimista**.
- `src/visualize.py`: seis figuras científicas.

## Ejecutar (Linux, macOS o Windows con Python 3.10+)

```bash
python -m pip install -r requirements.txt
python src/convert_features.py
python src/test_operator.py
python src/benchmark.py
python src/compare_external.py
python src/fragility_alternatives.py
python src/sensitivity.py
python src/visualize.py
jupyter nbconvert --execute --to notebook --inplace notebooks/estudio_redes_reales_ejecutado.ipynb
```

Los análisis de la tabla derivada y el cuaderno **funcionan desconectados** porque incluyen las observaciones resumidas. La auditoría **desde los CSV originales** requiere acceso a GitHub:

```bash
python src/extract_from_github.py
```

No se descargaron los CSV originales dentro del contenedor por bloqueo de acceso de red, pero **sí se procesaron sus contenidos** mediante el conector GitHub y se compararon exhaustivamente los 54 conteos de especies y aristas dirigidas. La copia derivada fue codificada en formato float32 y auditada con identificadores y controles. El script de descarga **no se ejecutó end-to-end** contra GitHub desde este contenedor; se verificó localmente el operador y el resto del procesamiento. Esto diferencia lo ejecutado de lo pendiente.

## Formulación

Para matriz simétrica no negativa de distancias de n>=3 nodos:

\[
\mathcal O(D)_{ij}=\frac{1}{n-2}\sum_{k\notin\{i,j\}}|D_{ik}-D_{jk}|.
\]

Se calculan D0, D1=O(D0), D2=O(D1). A partir de la **distribución no ordenada** de distancias se forman 6 atributos básicos de firma, normalizados por la distancia media original, y se comparan con 6 y con 11 descriptores de red clásicos. No se afirma que el operador sea nuevo; antecedente de agrupación iterada de perfiles: Dubnov et al. (2002).

## Diseño estadístico y resultados

- Zurich: 54 sitios, **67–116 familias/taxones vivos por grafo**, red trófica inferida por combinación de eDNA y *metaweb*. Se verificó 54/54 coincidencia con números de especies y enlaces publicados. Para calcular distancias, la red dirigida fue simetrizada y los recursos no vivos excluidos. Componentes desconectados se enlazaron con distancia ficticia max(finita)+1.
- Regresión Ridge(alpha=30), escalado en entrenamiento de cada pliegue, 5x25 reparticiones; contrastes emparejados por sitio con bootstrap 5000 repeticiones (observación espacialmente relacionada, IC exploratorios).
- Predicción de **fracción de superficie gris**: R² clásico ampliado -0.139; con firma -0.190 (**empeora**).
- Predicción de **NO₂**: R² clásico ampliado +0.069; con firma +0.028 (**empeora**).
- Fragilidad de la red **simulada** por eliminar nodos en orden de grado **inicial**: R² 0.812→0.826; mejora MSE 0.000052 (IC 95% por sitio -0.000017 a +0.000127: cruza cero).
- Fragilidad **simulada** eliminando el nodo de mayor grado **actualizado en cada paso**: R² 0.848→0.861; IC 95% mejora MSE -0.000014 a +0.000096 (cruza cero).
- Fragilidad **simulada** por eliminación **aleatoria** de nodos, 80 permutaciones por sitio: R² 0.829→0.879, mejora de MSE 0.00001946 (IC 95% 0.0000101 a 0.0000296; exploratorio, sin corrección por multiplicidad ni independencia espacial).
- AquaNet: 12 grafos de 6 biomas diferentes, 2 por bioma, biomasa dirigida reducida a grafo simple no dirigido: contra 6 métricas estáticas, R² 0.363→0.377 (leave-one-network-out) pero R² 0.384→0.365 (leave-one-habitat-out). Los IC incluyen cero. El resultado AquaNet es el mismo tipo de **fragilidad simulada** y tiene solo 12 redes.
- K-means k=2 formado solo con firma produce clases distintas de la base estática (ARI 0.032), pero la diferencia de urbanización media no resulta significativa (permutación p≈0.872). Una partición distinta **no es evidencia** de una nueva clasificación ecológica.

**Advertencias:** resultados son exploratorios y post hoc; el intervalo bootstrap no corrige todas las hipótesis consideradas; 54 sitios de una sola región ecológica no equivalen a 54 muestras biológicas independientes; ausencia de efecto sobre urbanización no contradice el artículo original, que combinó información de ecología, taxonomía, hábitat y vínculos dirigidos y empleó un diseño diferente. No se han comparado exhaustivamente métodos espectrales, kernels de grafos, grafos dirigidos, ni modelos de dinámica poblacional.

## Evidencia y bibliografía

- Perrelet et al. (2025), *Urbanisation Drives the Decoupling, Simplification, and Homogenization of Aquatic and Terrestrial Food Webs*, *Ecology Letters*, DOI [10.1111/ele.70212](https://doi.org/10.1111/ele.70212); fuentes [KPerrelet/Urban_food_webs](https://github.com/KPerrelet/Urban_food_webs), Zenodo [10.5281/zenodo.16947003](https://doi.org/10.5281/zenodo.16947003).
- Torre et al., [AquaNet: public collection of 173 aquatic food webs](https://github.com/davtorre/AquaNet), 12 subredes documentadas aquí.
- Dunne et al. (2002), *Network structure and biodiversity loss in food webs*, DOI [10.1046/j.1461-0248.2002.00354.x](https://doi.org/10.1046/j.1461-0248.2002.00354.x).
- [Robustness of rigid and adaptive networks to species loss (2017)](https://doi.org/10.1371/journal.pone.0189086).

## Qué faltaría para publicar un resultado aplicado

Contraste confirmatorio con redes alimentarias de **interacciones realmente observadas**, medidas de resistencia independientes (series temporales / supervivencia o biomasa), incertidumbre en enlaces, modelos dirigidos de energía, protocolos preregistrados, más biomas y competidores de kernels y modelos espectrales. Solo una mejora reproducible después de esos controles justificaría proponer la firma como descriptor con ventaja aplicada.
