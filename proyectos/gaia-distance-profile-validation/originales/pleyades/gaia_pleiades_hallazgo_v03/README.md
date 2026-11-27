# Gaia DR3 / Pléyades — subpoblación cinemática relacional (v0.3)

**Fecha del estudio:** 10 de octubre de 2026. **Estado:** hallazgo exploratorio, no descubrimiento astronómico confirmado. **Objeto:** operador de perfiles de distancias aplicado a una muestra real de Gaia DR3.

## Resultado principal

Se cruzaron **1.143** fuentes de Gaia DR3 con probabilidades fotométricas de binariedad del catálogo de Liu, Shao y Li (2025). Para la submuestra de **319 estrellas** con `bp_rp <= 2`, se utilizaron paralaje y movimientos propios, después de retirar tendencias lineales relacionadas con la posición celeste y el paralaje. **RUWE, el indicador Gaia `non_single_star` y la probabilidad fotométrica Pb no intervinieron en las distancias ni en el agrupamiento.**

Se construyó la distancia euclídea de tres rasgos escalados robustamente, se calculó una iteración del operador

\[
{\cal O}(d)_{ij}={1\over n-2}\sum_{k\ne i,j}|d_{ik}-d_{jk}|,
\]

y se construyeron dos grupos con `k-medoids`:

| Indicador | Grupo enriquecido | Otro grupo |
|---|---:|---:|
| Estrellas | 112 | 207 |
| RUWE > 1,4 | **44 (39,3 %)** | 19 (9,2 %) |
| Solución Gaia NSS | **14 (12,5 %)** | 1 (0,48 %) |

**Advertencia:** se inspeccionaron varias configuraciones y este resultado se escogió después de esa exploración. Por tanto, los contrastes de asociación son descriptivos, no pruebas confirmatorias independientes de una nueva clase estelar.

## Mejora real, pero modesta, en estimar RUWE alto

En tres repeticiones de validación cruzada de cinco partes, con **RUWE excluido de las distancias y de los ajustes de perspectiva**, la predicción a partir de 15 vecinos dio:

| Método | AUC medio | Brier medio (menor = mejor) |
|---|---:|---:|
| Distancias originales | 0,7598 | 0,1326 |
| Una aplicación del operador | **0,7793** | **0,1213** |

Reducción relativa de Brier: **8,5 %**. Las tres repeticiones utilizan los mismos objetos, divididos de distintas maneras; no equivalen a validaciones externas. El entrenamiento de la puntuación de vecinos utiliza etiquetas RUWE únicamente de las estrellas en el pliegue de entrenamiento. Las distancias son transductivas: utilizan atributos sin etiqueta de toda la submuestra.

**Control alternativo:** un detector clásico que ordena estrellas por distancia al centro cinemático también obtuvo una AUC de 0,804 sobre todos los datos; el operador no es universalmente superior.

## Candidatos seleccionados

Cinco fuentes de mayor interés tienen `Pb < 0,8`, RUWE > 1,4, indicador principal Gaia NSS=0, pertenecen al grupo enriquecido y cumplen filtros básicos `ipd_frac_multi_peak<=2`, `ipd_gof_harmonic_amplitude<0.1`, `visibility_periods_used>11` y `G<19`.

- **66502281478384000 (HII 2284):** Pb=0,438, RUWE=7,325; aparece como binaria espectroscópica **SB1** en Wang et al. (2026).
- **70024154658949120 (TRU S93):** Pb=0,411, RUWE=6,652; aparece como **SB1** en el mismo artículo.
- **65030344643851776:** Pb=0,490, RUWE=3,242, NSS=0; estado espectroscópico **no verificado**. Candidata prioritaria para contraste con SIMBAD, Gaia NSS y catálogos externos.
- **51742471745296768:** Pb=0,223, RUWE=1,472; anomalía marginal.
- **66499154741977216:** Pb=0,042, RUWE=1,422; anomalía marginal.

Los dos primeros son **validaciones retrospectivas de binarias conocidas**, no descubrimientos inéditos. Los tres últimos tampoco pueden llamarse estrellas binarias nuevas sin verificación adicional. El filtro fotométrico completo por exceso de flujo `C*` de Gaia **no se implementó**; los filtros básicos son necesarios, no suficientes.

## Antecedentes que limitan la novedad

- **Liu, Shao y Li (2025):** *Photometric Determination of Unresolved Main-sequence Binaries in the Pleiades*, Astronomical Journal 169, 116. https://doi.org/10.3847/1538-3881/ada380
- **Chi y Wang (2026):** *Kinematic Signatures of a Binary-rich Population in the Pleiades*, Astrophysical Journal 1006, 15. https://doi.org/10.3847/1538-4357/ae7bfb. Ya investiga la relación cinemática con estrellas binarias en las Pléyades.
- **Wang y colaboradores (2026):** *Tidal Synchronization of Binaries in Pleiades*, Astrophysical Journal 1000, 131. https://doi.org/10.3847/1538-4357/ae4a98. Documenta las binarias espectroscópicas HII 2284 y TRU S93.
- **ESA Gaia DR3 NSS:** https://gea.esac.esa.int/archive/documentation/GDR3/Data_analysis/chap_cu4nss/sec_cu4nss_intro/ssec_cu4nss_intro_inputfiltering.html. RUWE elevado no confirma binariedad.

## Reproducción

Los resultados numéricos observados están en `resultados_observados.json`. El catálogo Gaia original y la tabla fotométrica están publicados en:

- https://github.com/chihuanbin/Pleiades/blob/main/Pleiades_GAIA_ALL.csv
- https://github.com/chihuanbin/Pleiades/blob/main/member.txt

Identificadores de contenido Git: `b2bcf8784c2c6a9217522f8b9d7f5dd28080ab8a` y `f615bd3887952b149cebea1c95bbf5dc70277cdc`, respectivamente.

Para volver a generar los grupos y tablas con una conexión a Internet:

```bash
pip install -r requirements.txt
python reproducir_gaia.py --selftest
python reproducir_gaia.py --salida salida_gaia
```

En un entorno sin Internet, descargar antes los dos archivos y ejecutar:

```bash
python reproducir_gaia.py --gaia Pleiades_GAIA_ALL.csv --miembros member.txt --salida salida_gaia
```

El programa exporta grupos por `source_id`, candidatos con filtros básicos y validación cruzada interna. **No se ejecutó el reprocesamiento completo mediante Python en este contenedor porque no tiene conexión a la fuente de datos**; se verificaron las pruebas unitarias del operador y los resultados numéricos en este análisis mediante acceso a las tablas reales por la herramienta conectada a GitHub. Las repeticiones de validación cruzada generadas por Python usan el protocolo descrito con una implementación independiente, no necesariamente idénticos sorteos numéricos a los de la evaluación exploratoria inicial.

## Qué falta para publicar

1. Aplicar un modelo físico de movimiento proyectado y perspectiva, con correcciones y covarianzas de Gaia, no solo regresión lineal.
2. Corregir selección, duplicados, contaminaciones y exceso fotométrico de flujo C*.
3. Repetir en un segundo cúmulo estelar seleccionado por adelantado, con protocolo de evaluación congelado.
4. Comparar contra modelos modernos calibrados, detectores robustos de atípicos, métodos espectrales y modelos supervisados.
5. Contrastar las candidatas en SIMBAD, catálogos espectroscópicos, órbitas, variabilidad y estudios previos.
6. Hacer evaluación matemática independiente del operador y no llamar inéditos sus resultados sin una revisión bibliográfica exhaustiva.

En conclusión: **hay una agrupación operativa con asociación astronómica real y mejora interna de estimación**, pero no hay todavía una especie de estrella nueva ni evidencia de un algoritmo globalmente superior.
