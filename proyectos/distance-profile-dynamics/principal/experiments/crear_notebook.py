#!/usr/bin/env python3
"""Build and execute compact research notebook using saved experiments."""
from pathlib import Path
import nbformat as nbf
from nbclient import NotebookClient

root=Path(__file__).resolve().parents[1]
nb=nbf.v4.new_notebook()
nb.metadata.update({'kernelspec':{'display_name':'Python 3','language':'python','name':'python3'},
                    'language_info':{'name':'python'}})
md=lambda t:nbf.v4.new_markdown_cell(t)
code=lambda t:nbf.v4.new_code_cell(t)
nb.cells=[
 md('''# Transformación iterada de perfiles de distancia — cuaderno de investigación v0.2

## Resumen

Esta investigación verifica resultados sobre el operador de distancias y evalúa **sin ajuste retrospectivo de hiperparámetros** varias transformaciones frente a métodos de agrupación. **No se ha demostrado superioridad general ni originalidad de la construcción**. Se incluyen resultados adversos y un certificado matemático exacto para una desigualdad de estabilidad local.

**Lectura:** números calculados a partir de los JSON adjuntos. Las figuras se pueden regenerar; `K` es el verdadero número de clases para los experimentos de clustering (oráculo de evaluación, no aprendizaje de K).'''),
 md('## 1. Contexto y métodos'),
 code('''import json
from pathlib import Path
import numpy as np
import pandas as pd
from IPython import get_ipython
get_ipython().run_line_magic('matplotlib', 'inline')
import matplotlib.pyplot as plt
from IPython.display import display
ROOT = Path.cwd()
RES = ROOT / 'resultados'
bench = json.loads((RES/'benchmark.json').read_text())
stress = json.loads((RES/'estres.json').read_text())
frontera = json.loads((RES/'frontera_circulos.json').read_text())
cert = json.loads((RES/'verificacion_exacta.json').read_text())
rend = json.loads((RES/'rendimiento.json').read_text())
print('Estudio reproducible. Escenarios sintéticos:',len(bench['sinteticos']))
print('Certificados racionales verificados:',cert['hojas'])
print('Última condición registrada:',cert['conclusion'])'''),
 md('''### Supuestos fundamentales

- Se normalizan atributos con `StandardScaler` antes de calcular distancias euclídeas.
- Cada corrida sintética tiene 120 observaciones; 30 semillas por escenario.
- ARI evalúa las etiquetas verdaderas, pero las transformaciones no utilizan esas etiquetas.
- Clustering con número de grupos `K` oráculo; no equivale a detectar automáticamente K.
- El código de agrupamiento es **transductivo**: las distancias se recalculan con toda la muestra.
- La variante anclada garantiza convergencia en el problema matemático, **no** superioridad estadística.'''),
 md('## 2. Resultados de agrupación: siete escenarios'),
 code('''sel={'avg_raw':'Jerárquico D0','O2':'Dos pasos','mix_05':'Multiescala','anchor_030':'Anclado λ=0.30','spectral10':'Espectral, 10 vecinos'}
rows=[]
for name,v in bench['sinteticos'].items():
    rows.append({'Escenario':name,**{label:v['medias_ari'][key] for key,label in sel.items()}})
tab=pd.DataFrame(rows).set_index('Escenario').round(3)
display(tab)'''),
 code('''fig,ax=plt.subplots(figsize=(10.5,4.6))
for label in tab.columns:
    ax.plot(np.arange(len(tab)),tab[label],marker='o',lw=1.5,label=label)
ax.set_xticks(range(len(tab)),tab.index,rotation=20,ha='right')
ax.set_ylabel('ARI medio (30 semillas)')
ax.set_title('Ningún método supera sistemáticamente a los demás')
ax.axhline(0,color='gray',lw=.7)
ax.legend(ncol=3,fontsize=8,loc='lower left')
ax.grid(alpha=.15)
plt.tight_layout();plt.show()'''),
 md('## 3. Ruido y separación geométrica: círculos concéntricos'),
 code('''factors=frontera['factors'];noises=frontera['noises']
grid=np.array([[next(z['ARI_O2'] for z in frontera['records'] if z['factor']==f and z['noise']==n) for f in factors] for n in noises])
fig,ax=plt.subplots(figsize=(8,4.4))
im=ax.imshow(grid,vmin=0,vmax=1,aspect='auto')
ax.set_xticks(range(len(factors)),[str(f) for f in factors])
ax.set_yticks(range(len(noises)),[str(n) for n in noises])
ax.set_xlabel('Radio interior / radio exterior')
ax.set_ylabel('Ruido')
ax.set_title('ARI medio de O² (20 semillas por celda)')
for (iy,ix),v in np.ndenumerate(grid):
    ax.text(ix,iy,f'{v:.2f}',ha='center',va='center',fontsize=9,color='white' if v<.4 else 'black')
fig.colorbar(im,ax=ax,label='ARI')
plt.tight_layout();plt.show()'''),
 md('''Una configuración con radio interior `0.40` se agrupa muy bien, mientras que cambiar a `0.46` puede destruir esa ventaja. **Se trata de un patrón empírico en esta familia sintética**, no de una transición de fase demostrada.'''),
 md('## 4. Casos adversos: contaminación, duplicación y selección de grupos'),
 code('''display(pd.DataFrame([{'Atípicos añadidos':r['fraction'],**r['ari_media']} for r in stress['contaminacion_atipicos']]).round(3))
print('Duplicación (cambio absoluto medio sobre distancias previas):',round(stress['sensibilidad_duplicacion']['cambio_abs_medio_pares'],3))
print('Diferencia numérica máxima tras sumar una constante uniforme:',stress['invariancia_desplazamiento']['error_maximo_absoluto'])
print('Ejemplo de K elegido automáticamente en círculos mediante silueta:')
for run in bench['sinteticos']['circles']['seleccion_k_sin_etiquetas'][:5]:
    print({k:v['k_elegido'] for k,v in run.items()})'''),
 md('## 5. Incertidumbre: diferencias pareadas respecto de D0'),
 code('''rows=[]
for name,d in bench['diferencias_pareadas'].items():
    for method in ('O2','spectral10'):
        v=d[method]
        rows.append({'Escenario':name,'Método':method,'Diferencia media ARI':v['media'],
                     'IC bootstrap inferior':v['ic_95_remuestreo'][0],
                     'IC bootstrap superior':v['ic_95_remuestreo'][1]})
display(pd.DataFrame(rows).round(3))'''),
 md('''Los intervalos bootstrap re-muestrean semillas sintéticas emparejadas. No se consideran pruebas confirmatorias ni se corrigen por comparaciones múltiples.'''),
 md('## 6. Rendimiento computacional'),
 code('''times=pd.DataFrame(rend['benchmarks'])
display(times[['n','pdist_segundos','numba_segundos','broadcast_temporal_estimado_MB']].round(4))
fig,ax=plt.subplots(figsize=(8,4))
ax.plot(times['n'],times['pdist_segundos'],'o-',label='SciPy pdist')
ax.plot(times['n'],times['numba_segundos'],'s--',label='Numba')
ax.set_xlabel('Observaciones');ax.set_ylabel('Segundos por paso')
ax.set_title('Tiempo real medido en este entorno (sin compilación JIT)')
ax.legend();ax.grid(alpha=.2)
plt.tight_layout();plt.show()'''),
 md('## 7. Certificación exacta del lema 3+1'),
 code('''from experiments.verificar_certificado_exacto import run as verificar_exactamente
verificar_exactamente()'''),
 md('## 8. Clasificación KNN: control transductivo'),
 code('''knn=json.loads((RES/'knn.json').read_text())
row=[]
for name,v in knn['datasets'].items():
    score=v['scores']['3']
    row.append({'Dataset':name, 'Distancia original':score['D0']['media'],
                'Operador dos pasos':score['O2']['media'],
                'Multiescala':score['multiescala']['media'],
                'Anclado':score['anclado']['media']})
display(pd.DataFrame(row).set_index('Dataset').round(3))'''),
 md('''KNN se evaluó por validación cruzada estratificada, pero las transformaciones se calcularon con las características de todas las observaciones; por tanto, los resultados son **transductivos**. No existe ventaja consistente y no deben confundirse con un experimento inductivo fuera de muestra.'''),
 md('## 9. Ensayos aleatorios de invariantes'),
 code('''fuzz=json.loads((RES/'fuzz.json').read_text())
print('Muestras auditadas:',fuzz['total'])
print('Comprobaciones:',fuzz['por_tipo'])
print('Error máximo al comparar con implementación independiente:',fuzz['error_referencia_max'])
print('Error de invariancia por desplazamiento:',fuzz['error_traslacion_max'])'''),
 md('''## 10. Conclusiones y próximos controles

1. Hay resultados matemáticos verificables, en particular `O(D+c(J-I))=O(D)` y la cota óptima certificada `Y_(t+3) <= Y_t/2` en el régimen local de cuatro puntos de tipo 3+1.
2. El agrupamiento basado en las distancias transformadas puede mejorar el enlace promedio en determinadas geometrías, pero también falla. En clasificación KNN transductiva, las transformaciones en general no aportaron una mejora uniforme.
3. La versión anclada aporta una garantía de estabilidad matemática; esa garantía **no predice el ARI**.
4. Antes de arXiv: auditoría externa de la demostración, revisión de originalidad, evaluación preespecificada y fuera de muestra, y comparación ajustada con métodos espectrales y otros baselines.

**Conclusión:** conservar el programa de investigación matemática y tratar el algoritmo aplicado como hipótesis, no como rendimiento probado.''')
]
out=root/'cuaderno_experimentos.ipynb'
nbf.write(nb,out)
nbf.validate(nb)
client=NotebookClient(nb,timeout=180,kernel_name='python3',allow_errors=False)
client.execute(cwd=str(root))
nbf.write(nb,out)
nbf.validate(nb)
print('Notebook escrito y ejecutado:',out, 'celdas',len(nb.cells),'salidas',sum(bool(c.get('outputs')) for c in nb.cells if c.cell_type=='code'))
