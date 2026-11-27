from pathlib import Path
import json
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from matplotlib.ticker import PercentFormatter

BASE=Path(__file__).resolve().parent
R=json.loads((BASE/'resultados_observados.json').read_text(encoding='utf-8'))
C=pd.read_csv(BASE/'candidatos_priorizados.csv', dtype={'source_id':'string'})
F=BASE/'figuras';F.mkdir(exist_ok=True)

# 1: Agrupamiento kmedoids, mismo k=2 y mismos datos reales.
fig,ax=plt.subplots(figsize=(8.6,4.4))
vals=np.array([[30/148,33/171],[44/112,19/207]])*100
x=np.arange(2);w=.29
for i,lab in enumerate(['Grupo más enriquecido','Segundo grupo']):
    b=ax.bar(x+(i-.5)*w, vals[:,i], width=w,label=lab)
    ax.bar_label(b,fmt='%.1f%%',padding=3)
ax.set_xticks(x,['K-medoids original','K-medoids + operador'])
ax.set_ylabel('Fuentes con RUWE > 1,4 (%)')
ax.set_ylim(0,53)
ax.set_title('Pléyades (Gaia DR3): agrupación cinemática y anomalías astrométricas')
ax.legend(frameon=False,loc='upper left')
ax.spines[['top','right']].set_visible(False)
fig.tight_layout();fig.savefig(F/'enriquecimiento_ruwe.png',dpi=200);plt.close(fig)

# 2: heldout AUC y Brier; dos figuras distintas para no forzar ejes.
CV=R['validacion_cruzada_interna_5_folds']
keys=[('original_kmedoids2','K-medoids, original'),('operador_kmedoids2','K-medoids, operador'),('radial_clasico_en_dos_grupos','Radio clásico'),('modelo_original_kNN15','15-NN, original'),('modelo_operador_kNN15','15-NN, operador')]
for metric,filename,label in [('auc','comparacion_auc.png','AUC (mayor es mejor)'),('brier','comparacion_brier.png','Error Brier (menor es mejor)')]:
    avgs=[np.mean(CV[k][metric]) for k,_ in keys]
    sds=[np.std(CV[k][metric],ddof=1) for k,_ in keys]
    fig,ax=plt.subplots(figsize=(9.2,4.6));x=np.arange(len(keys))
    ax.bar(x,avgs,yerr=sds,capsize=4)
    ax.set_xticks(x,[v for _,v in keys],rotation=15,ha='right')
    ax.set_ylabel(label)
    ax.set_title(f'Validación cruzada interna: {label}')
    ax.set_ylim((0,1) if metric=='auc' else (0,.18))
    for j,v in enumerate(avgs):ax.text(j,v+max(sds[j],.006)+.005,f'{v:.3f}',ha='center',fontsize=9)
    ax.spines[['top','right']].set_visible(False)
    fig.tight_layout();fig.savefig(F/filename,dpi=200);plt.close(fig)

# 3: candidates; text labels are source IDs for auditability.
fig,ax=plt.subplots(figsize=(8.8,5.0))
ax.scatter(C['Pb_fotometrica'],C['RUWE'],s=50)
for _,r in C.iterrows():
    text=str(r['source_id'])
    ax.annotate(text, (r['Pb_fotometrica'],r['RUWE']),xytext=(5,5),textcoords='offset points',fontsize=8)
ax.axvline(.5,ls='--',alpha=.5)
ax.axhline(1.4,ls='--',alpha=.5)
ax.set_xlabel('Probabilidad fotométrica publicada Pb (Liu et al., 2025)')
ax.set_ylabel('RUWE Gaia DR3')
ax.set_title('Cinco fuentes para verificación independiente (dos SB1 ya conocidas)')
ax.set_xlim(0,1)
ax.spines[['top','right']].set_visible(False)
fig.tight_layout();fig.savefig(F/'candidatos_pb_ruwe.png',dpi=200);plt.close(fig)
print('Gráficos escritos:',*[str(f.name) for f in F.glob('*.png')])
