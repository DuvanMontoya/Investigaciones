# Gaia DR3 / Híades — Auditoría del operador de perfiles de distancia

**Fecha de corte:** 10 de octubre de 2026. **Estado:** estudio exploratorio reproducible; **NO** hay descubrimiento de una nueva clase estelar. **El acceso directo al archivo oficial ESA Gaia TAP no estuvo disponible en esta ejecución**, por lo que el resultado calculado utiliza una extracción *derivada de Gaia DR3*, publicada por un tercero y reconstruida con cuantización explícita. Incluimos un descargador oficial reproducible que **no se ejecutó** aquí.

## Conclusión ejecutiva

- El análisis físicamente corregido retuvo **150 estrellas** de las Híades (8 registros de los 158 iniciales no tenían color BP-RP real). **111/150** tienen velocidad radial Gaia reportada. **50/150** presentan `RUWE > 1.4`, que es indicador de calidad astrométrica y *no* prueba de binariedad.
- Usamos las bases vectoriales de cada dirección celeste y el factor de conversión 4.740470446 para estimar la velocidad espacial común del cúmulo por mínimos cuadrados robustos en las componentes tangenciales y las velocidades radiales disponibles. Después se calcularon velocidades tangenciales residuales, junto con paralaje, normalizados mediante IQR. Esto remueve **perspectiva geométrica de velocidad común**, pero no constituye un modelo dinámico de mareas ni considera las covarianzas completas de Gaia.
- Cinco reordenamientos de validación cruzada estratificada de 5 partes, con **15 vecinos etiquetados y sin usar RUWE al construir distancias**, obtuvieron:

| Resultado | Distancias euclídeas corregidas | Transformación O1 |
|---|---:|---:|
| AUC RUWE alto | 0,6977 | **0,7139** |
| Brier | 0,1990 | **0,1861** |
| Precisión promedio | 0,5624 | **0,6150** |

La diferencia de AUC para los promedios de predicciones fuera de muestra fue **+0,0144**, con intervalo bootstrap pareado 95 % **[−0,0317, +0,0589]**: **no hay prueba concluyente de una mejora**. Las repeticiones son sobre el mismo catálogo explorado anteriormente y el análisis es transductivo (las covariables de todas las estrellas intervienen en la geometría).

- Una partición `k-medoids` en la matriz O1 detectó **27 estrellas, de las cuales 19 tienen RUWE alto** (70,4 %), frente a 31/123 (25,2 %) fuera. El mismo `k-medoids` sobre Euclídea no logró una separación comparable. **PERO esas 27 estrellas son exactamente las 27 con mayor distancia radial estandarizada al centro**. Por tanto, **no se identificó un grupo que no pudiera recuperarse mediante un detector clásico de anomalías**.
- A igual presupuesto de 27 candidatas, Local Outlier Factor (15 vecinos) recuperó 21 con RUWE alto; radial / Isolation Forest recuperaron 19. AUROC no supervisadas: radio robusto 0,778; LOF 0,772; Isolation Forest 0,777; distancia al 15.º vecino transformada 0,776.
- Cruce con Torniamenti y colaboradores (2023), tabla 5: la tabla lista 56 **candidatas** binarias basadas en exceso de ruido astrométrico y espectroscópico de Gaia; **19 están en nuestras 150**; **11/27** pertenecen al grupo O1 y **8/123** al resto (Fisher exploratorio p ≈ 2,66×10⁻⁵). No es validación espectroscópica completamente independiente porque el artículo utiliza Gaia.
- **Pendiente:** cruce confirmado con el monitoreo espectroscópico terrestre de **Torres, Stefanik y Latham (2026)** y reextracción exacta ESA TAP. El manuscrito de Torres contiene observaciones de ~625 estrellas; aquí no obtuvimos una tabla de `source_id` con etiquetas positivas y negativas verificadas, y no se inventó ese cruce.

## Operador

\[
\mathcal O(D)_{ij}=\frac{1}{n-2}\sum_{k\ne i,j}|D_{ik}-D_{jk}|,\qquad n\ge3.
\]

Se calcula en `analisis_fisico.py` con la identidad de perfiles completos, restando los dos términos de los extremos. Una sola iteración es la transformación evaluada; el límite completo puede destruir información.

## Procedencia verificable de los datos

1. CSV de Híades, derivado de Gaia DR3, repositorio de investigación público: `https://github.com/nicolasbojacarojas/clusterization_project/blob/d389585ca9df95900c57159a77739924022971c8/dev/pasantia/analisis_detallado_hyades.csv`.
2. SHA de blob GitHub `030f1b42ff5bee2473d2e72a604b0d58fa983940`. Selección inicial: probabilidad de pertenencia publicada ≥0,8, `BP-RP <= 2`, paralaje positivo y registros completos; esos criterios no han sido validados independientemente contra el artículo fuente.
3. La exportación local se reconstruyó a partir de 158 registros y fue **cuantizada a 16 bits por campo** por restricciones del entorno; sus límites máximos de error están en `data/packed_schema.json`. El CSV compacto **no es** el fichero fuente completo ni una extracción oficial directa.
4. Cotejo de 56 candidatas Gaia (no binarias confirmadas independientemente): Torniamenti et al., *MNRAS* 524, 1965 (2023), `https://academic.oup.com/view-large/410971561`. Sus IDs se guardan en `data/torniamenti_2023_tabla5_sourceids.txt`.
5. Fuente externa idónea para un futuro cotejo confirmatorio: Torres et al., *ApJS* 283:81 (2026), `https://doi.org/10.3847/1538-4365/ae4fbb`, su estudio de velocidades radiales a lo largo de 45 años. Necesitamos los códigos orbitales **SB1, SB2, etc.**, más negativas **realmente observadas**, enlazados con Gaia DR3 `source_id`.

## Uso / reproducción

Instale: `python -m pip install -r requirements.txt`

```bash
python analisis_fisico.py
python auditoria_independiente.py
# Red requiere conexión externa con el servidor ESA; no se ejecutó aquí:
python extraer_gaia_oficial.py --input catalogo_resultados.csv --output datos_gaia_oficial
# Reanalizar tras completar el CSV oficial:
python -c "from analisis_fisico import analyze; analyze('datos_gaia_oficial/gaia_dr3_oficial_exacta.csv')"
# Validación espectroscópica con etiquetas verdaderamente independientes de Gaia:
python cruzar_espectroscopia.py --labels ruta/a/etiquetas_verificadas.csv
```

**Nota:** reanalizar con un CSV nuevo sobrescribe `catalogo_resultados.csv` y `resultados_fisicos.json` del estudio exploratorio. Haga una copia antes. Además, revise que la descarga oficial conserve idénticos IDs y criterios de membresía, pues el código de reanálisis por defecto no impone una probabilidad de pertenencia del catálogo tercero.

El fichero de etiquetas exige `source_id,binary_confirmed` (1 = binaria confirmada con órbita o RV de telescopio independiente; 0 = estrella monitorizada y robustamente considerada no binaria; vacío = desconocida). **Nunca tratar una estrella ausente de un catálogo de binarias como solitaria confirmada.** `cruzar_espectroscopia.py` aplica esta salvaguarda.

## Archivos clave

- `analisis_fisico.py`: inferencia de velocidad espacial y análisis RUWE.
- `auditoria_independiente.py`: controles LOF, Isolation Forest, radial clásico y Torniamenti 2023.
- `extraer_gaia_oficial.py`: consulta oficial a Gaia TAP (preparada, **no ejecutada**).
- `cruzar_espectroscopia.py`: esquema seguro para comparación con seguimiento espectroscópico independiente.
- `catalogo_resultados.csv`: 150 estrellas, `source_id`, grupos, probabilidades fuera de pliegue, medidas y coincidencias de candidatos de literatura.
- `resultados_fisicos.json` y `auditoria_independiente.json`: métricas y pruebas numeradas.
- `figures/`: comparación de resultados. `cuaderno_validacion.ipynb`: cuaderno ejecutado y auditado.
- `informe_tecnico.pdf`: informe breve de investigación con resultados y limitaciones.

## Qué NO puede concluirse

No se ha descubierto una nueva clase o familia astronómica, ni se ha validado la capacidad de detectar binarias mediante etiquetas espectroscópicas independientes. Los grupos y valores p son exploratorios, la muestra viene de un catálogo derivado y RUWE no representa verdad física. La coincidencia exacta con los atípicos clásicos no respalda una clasificación inédita.
