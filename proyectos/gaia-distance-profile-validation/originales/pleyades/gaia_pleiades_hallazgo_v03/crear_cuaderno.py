from pathlib import Path
import nbformat as nbf
from nbclient import NotebookClient
base=Path(__file__).resolve().parent
md=nbf.v4.new_markdown_cell
code=nbf.v4.new_code_cell
nb=nbf.v4.new_notebook()
nb.metadata={'kernelspec':{'display_name':'Python 3','language':'python','name':'python3'},'language_info':{'name':'python'}}
nb.cells=[
 md('''# Gaia DR3 — Pléyades: experimento relacional

## tl;dr
319 estrellas con BP−RP ≤ 2. Tras una transformación, k-medoids produjo grupos de 112 y 207 estrellas. Indicadores RUWE elevado: 44/112 y 19/207; fuentes Gaia con NSS: 14/112 y 1/207. En validación interna, AUC de 15-NN 0,760→0,779 y Brier 0,133→0,121. **No representa una nueva clase estelar confirmada.**'''),
 md('''## Contexto y métodos

Fuentes: Gaia DR3 en el repositorio asociado a Chi y Wang (2026); probabilidades Pb de Liu, Shao y Li (2025). El código de reprocesamiento de Gaia está en `reproducir_gaia.py` y requiere conexión o archivos locales. Este cuaderno se ejecuta offline porque visualiza los **agregados calculados previamente con los datos reales**. RUWE, NSS y Pb se excluyeron de las distancias. La regresión lineal de movimiento propio es una aproximación, no una corrección física integral de perspectiva. Los parámetros fueron escogidos tras exploración.'''),
 code('''import json
from pathlib import Path
import numpy as np
import pandas as pd
from IPython.display import display, Image
base=Path.cwd()
r=json.loads((base / 'resultados_observados.json').read_text(encoding='utf-8'))
candidates=pd.read_csv(base / 'candidatos_priorizados.csv', dtype={'source_id':'string'})
print('Muestra Gaia DR3:',r['seleccion']['estrellas_bp_rp_le_2'])
print('Candidatos documentados:',len(candidates))'''),
 md('## 1. Agrupaciones y señales astronómicas'),
 code('''gr=r['grupos_operador']
summary=pd.DataFrame({
 'grupo':['Enriquecido','Resto'],
 'n':[gr['enriquecido']['n'],gr['resto']['n']],
 'RUWE >1.4':[gr['enriquecido']['ruwe_mayor_1_4'],gr['resto']['ruwe_mayor_1_4']],
 'Gaia NSS':[gr['enriquecido']['gaia_nss'],gr['resto']['gaia_nss']]})
display(summary)
display(Image(filename=str(base/'figuras'/'enriquecimiento_ruwe.png')))'''),
 md('''## 2. Calidad de la estimación probabilística

Se predice RUWE>1,4, **no** la probabilidad de binariedad confirmada. La prueba incluye tres reordenaciones de validación cruzada de cinco partes sobre las mismas estrellas. Es transductiva y posselección.'''),
 code('''c=r['validacion_cruzada_interna_5_folds']
names={'modelo_original_kNN15':'15-NN original','modelo_operador_kNN15':'15-NN transformado',
 'original_kmedoids2':'K-medoids original','operador_kmedoids2':'K-medoids transformado',
 'radial_clasico_en_dos_grupos':'Control radial clásico'}
display(pd.DataFrame([{'modelo':name,'AUC media':round(float(np.mean(c[k]['auc'])),4),
 'Brier medio':round(float(np.mean(c[k]['brier'])),4)} for k,name in names.items()]))
display(Image(filename=str(base/'figuras'/'comparacion_auc.png')))
display(Image(filename=str(base/'figuras'/'comparacion_brier.png')))'''),
 md('''## 3. Cinco fuentes para contraste externo

Las binarias espectroscópicas conocidas HII 2284 y TRU S93 están documentadas por Wang et al. (2026), **no son descubrimientos nuevos**. Las otras tres fuentes carecen de validación independiente en este trabajo. A las cinco se les aplicaron filtros básicos de calidad IPD/visibilidad; faltan los controles fotométricos completos de Gaia.'''),
 code('''display(candidates[['source_id','Pb_fotometrica','RUWE','identificacion_independiente']])
display(Image(filename=str(base/'figuras'/'candidatos_pb_ruwe.png')))'''),
 md('''## Takeaways

- Hay una separación operacional asociada con un marcador astrométrico independiente de las variables usadas.
- La transformación mejora de manera modesta las predicciones de 15 vecinos respecto de la distancia original en la misma muestra.
- Métodos clásicos de detección de atípicos también son competitivos.
- Un trabajo reciente, Chi y Wang (2026), ya investiga la relación entre cinemática y binariedad en las Pléyades; la novedad física **no está demostrada**.
- Se requiere reproducción en otro cúmulo, perspectiva física, tratamiento de errores y confrontación espectroscópica.

**Referencias:** Liu et al. 2025 DOI 10.3847/1538-3881/ada380; Chi & Wang 2026 DOI 10.3847/1538-4357/ae7bfb; Wang et al. 2026 DOI 10.3847/1538-4357/ae4a98.''')
]
nbf.validate(nb)
NotebookClient(nb,timeout=90,kernel_name='python3',resources={'metadata':{'path':str(base)}}).execute()
nbf.write(nb,base/'cuaderno_resumen_ejecutado.ipynb')
print('Cuaderno validado y ejecutado:', len(nb.cells),'celdas')
