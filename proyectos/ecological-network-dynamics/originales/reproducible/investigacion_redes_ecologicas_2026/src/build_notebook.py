"""Generate an executable, self-contained Jupyter report from cached, sourced data."""
from pathlib import Path
import nbformat as nbf
BASE=Path(__file__).resolve().parents[1]
n=nbf.v4.new_notebook()
c=[]
def md(x):c.append(nbf.v4.new_markdown_cell(x))
def code(x):c.append(nbf.v4.new_code_cell(x))
md('''# Firma dinámica de distancia sobre redes ecológicas reales

**Informe reproducible | 10 de octubre de 2026**

## Resumen

Se analizaron **54 redes alimentarias reconstruidas** a partir del estudio de Perrelet *et al.* (2025) y **12 redes acuáticas de AquaNet**. La firma de dos iteraciones **no mejoró** la predicción fuera de muestra de dos variables ambientales observadas. La predicción de la fragmentación **simulada** mejoró ligeramente (R² 0,812 → 0,826 en 54 sitios), pero el IC bootstrap del incremento incluye cero. En el segundo conjunto independiente, la ventaja es pequeña y no se mantiene al excluir completamente un hábitat.

**Precisión conceptual:** las 54 redes por sitio están inferidas por ocurrencias de taxones y una metaweb; la fragmentación es una simulación determinista de eliminación de nodos, **no estabilidad ecosistémica medida en campo**.

Fuentes: [Artículo (DOI)](https://doi.org/10.1111/ele.70212), [datos de Zurich](https://github.com/KPerrelet/Urban_food_webs), [AquaNet](https://github.com/davtorre/AquaNet). El archivo `data/provenance.json` fija SHA de las fuentes.
''')
md('## Métodos y controles')
md('''Definimos para una matriz de distancias $D$:

$$\\mathcal O(D)_{ij}=\\frac{1}{n-2}\\sum_{k\\notin\\{i,j\\}} |D_{ik}-D_{jk}|.$$

Para cada grafo dirigido de alimentación se eliminaron categorías de recursos no vivientes, se simetrizaron las aristas y se usaron distancias mínimas no ponderadas. **Disconexión:** distancias infinitas imputadas como una unidad más que la máxima distancia finita del mismo grafo. Esta es una decisión metodológica, no una propiedad biológica.

Se calcularon medias, desviaciones, cuantiles y proporciones de ceros de $D_1=\\mathcal O(D_0)$ y $D_2=\\mathcal O(D_1)$. Comparadores: riqueza, enlaces, densidad, grado, modularidad, nivel trófico, etc. Se utilizó regresión Ridge con 5 pliegues × 25 semillas, escalado dentro del entrenamiento y penalización fija $\\alpha=30$. Un bootstrap por sitio cuantificó la incertidumbre del cambio incremental. Como muestra externa se emplearon 12 redes de AquaNet con validación leave-one-network-out y leave-one-habitat-out.
''')
md('### 1. Cargar datos con procedencia trazable')
code('''from pathlib import Path
import numpy as np, pandas as pd, json
import matplotlib.pyplot as plt
from IPython.display import display, Image
ROOT=Path.cwd()
assert (ROOT/'data'/'metricas_54_sitios.csv').exists(), 'Ejecutar desde la carpeta raíz del proyecto'
observaciones=pd.read_csv(ROOT/'data'/'metricas_54_sitios.csv')
aquanet=pd.read_csv(ROOT/'data'/'aquanet_12_redes.csv')
resultados=json.loads((ROOT/'resultados'/'benchmark.json').read_text())
externa=json.loads((ROOT/'resultados'/'aqua_independent.json').read_text())
print('Zurich:', observaciones.shape, 'sitios únicos:',observaciones.site_no.nunique())
print('AquaNet:',aquanet.shape,'biomas:',aquanet.biome.unique().tolist())
assert len(observaciones)==54 and len(aquanet)==12
assert observaciones.isna().sum().sum()==0
display(observaciones[['site_no','n','edges_directed','grey500_frac','o1_mean_ratio','o2_mean_ratio']].head())''')
md('### 2. Comprobación primaria: indicadores ambientales independientes')
code('''targets=[('grey500_frac','Proporción de suelo gris'),('no2','NO₂ ambiental'),('target_robustness','Fragmentación simulada')]
rows=[]
for key,label in targets:
    blocks=resultados['cross_validation'][key]['scores']
    for name in ['nulo','estatico_ampliado','ampliado_mas_firma']:
        rows.append({'objetivo':label,'modelo':name,'R2_CV':round(blocks[name]['r2_mean'],4),'RMSE_CV':round(blocks[name]['rmse_mean'],4)})
display(pd.DataFrame(rows))
display(Image(filename=str(ROOT/'figuras'/'comparacion_r2.png'),width=950))''')
md('**Interpretación:** el rendimiento para las dos mediciones ambientales no mejora. La señal positiva pertenece a un resultado construido por simulación a partir del mismo grafo.')
md('### 3. Incertidumbre del incremento y pruebas sin etiquetas')
code('''x=resultados['cross_validation']['target_robustness']['incremental_comparisons']['ampliado_mas_firma_vs_estatico_ampliado']
print('Reducción MSE media:',x['mean_mse_reduction'])
print('IC 95% bootstrap por sitio:',x['bootstrap_95pct_CI_mse_reduction'])
for name, info in resultados['unsupervised'].items():
    if name=='comparisons':continue
    print(name,'tamaños',info['sizes'],'medias urbanas',np.round(info['means_grey500_frac'],3),'p permutación',round(info['permutation_p_two_sided_fixed_labels'],3))
display(Image(filename=str(ROOT/'figuras'/'incertidumbre_fragmentacion.png'),width=850))
display(Image(filename=str(ROOT/'figuras'/'firmas_y_urbanizacion.png'),width=850))''')
md('### 4. Control independiente: AquaNet')
code('''for protocol,data in externa['results'].items():
    print('\\n',protocol)
    for name in ['basico','basico_firma','estatico','estatico_firma']:
        x=data['scores'][name]
        print(f'{name:20s}  R²={x["R2"]:+.3f}  RMSE={x["RMSE"]:.4f}')
display(Image(filename=str(ROOT/'figuras'/'aqua_control_independiente.png'),width=900))''')
md('**Interpretación:** la pequeña ventaja incremental cambia de signo con el criterio más estricto de excluir un hábitat entero. AquaNet tiene solo 12 redes y su objetivo también es una simulación estructural.')
md('### 5. Sensibilidad a la regularización y datos de seguimiento')
code('''s=pd.read_csv(ROOT/'resultados'/'sensitivity.csv')
for name in ['grey500_frac','target_robustness']:
    p=s[s.outcome.eq(name)].pivot(index='alpha',columns='model',values='mean_r2')
    print(name);display(p.round(3))
display(Image(filename=str(ROOT/'figuras'/'aqua_firma_por_habitat.png'),width=900))''')
md('''## Conclusión

**Resultado positivo pero no confirmado:** la firma captura variación estructural complementaria en una simulación de fragmentación. **Resultado negativo observado:** no mejora las predicciones ambientales estudiadas y no sustenta una clasificación ecológica nueva. La mejora no está certificada estadísticamente y la extrapolación entre biomas es frágil.

El siguiente estudio debe definir por anticipado una hipótesis física independiente, verificar decisiones de simetrización y distancias desconectadas, utilizar grafos con interacciones observadas y contrastar con descriptores espectrales, motivos y kernels establecidos. No se debe publicar este ejercicio como demostración de superioridad ni como descubrimiento de tipos de ecosistema inéditos.

**Reproducción:** `python src/test_operator.py`, `python src/benchmark.py`, `python src/compare_external.py`, `python src/sensitivity.py`. Reextracción completa de fuentes originales (requiere acceso de red): `python src/extract_from_github.py`.
''')
n.cells=c
n.metadata={'kernelspec':{'display_name':'Python 3','language':'python','name':'python3'},'language_info':{'name':'python','version':'3.13'}}
out=BASE/'notebooks'/'estudio_redes_reales_ejecutado.ipynb'
nbf.write(n,str(out));print('Notebook created',out)
