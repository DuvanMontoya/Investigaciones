"""Generate self-contained scientific figures from observed verified feature snapshots."""
from pathlib import Path
import pandas as pd
import numpy as np
import json
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import matplotlib.ticker as mtick
BASE=Path(__file__).resolve().parents[1]
F=BASE/'figuras';F.mkdir(exist_ok=True)
Z=pd.read_csv(BASE/'data'/'metricas_54_sitios.csv')
A=pd.read_csv(BASE/'data'/'aquanet_12_redes.csv')
R=json.loads((BASE/'resultados'/'benchmark.json').read_text())
H=json.loads((BASE/'resultados'/'aqua_independent.json').read_text())
plt.rcParams.update({'font.family':'DejaVu Sans','font.size':10,'axes.spines.top':False,'axes.spines.right':False,'savefig.dpi':180,'axes.titleweight':'bold','axes.labelsize':10})

# 1: out-of-sample R2: core vs dynamic across field and simulated outcomes.
outcomes=[('grey500_frac','Cobertura urbana (observada)'),('no2','NO₂ (observado)'),('target_robustness','Fragmentación simulada')]
xx=np.arange(len(outcomes));w=.33
fig,ax=plt.subplots(figsize=(9.2,4.1))
for off,name,color,label in [(-w/2,'estatico_ampliado','#64748b','Descriptores clásicos'),(w/2,'ampliado_mas_firma','#087e8b','Clásicos + firma dinámica')]:
    vals=[R['cross_validation'][z]['scores'][name]['r2_mean'] for z,_ in outcomes]
    bar=ax.bar(xx+off,vals,width=w,label=label,color=color)
    for b,v in zip(bar,vals):ax.text(b.get_x()+b.get_width()/2,v+(0.02 if v>=0 else -.04),f'{v:.3f}',ha='center',fontsize=9)
ax.set_xticks(xx,[x[1] for x in outcomes]);ax.set_ylim(-.35,1.02);ax.axhline(0,color='black',linewidth=.7,alpha=.5);ax.set_ylabel('R² fuera de muestra (más alto = mejor)');ax.set_title('La firma no mejora las variables ecológicas observadas');ax.legend(loc='upper left',frameon=False,fontsize=9)
fig.text(.02,.015,'54 sitios; Ridge α=30; 5 pliegues × 25 semillas. La fragmentación es simulada, no observada.',fontsize=8,color='#475569');fig.tight_layout(rect=[0,.04,1,1]);fig.savefig(F/'comparacion_r2.png');plt.close(fig)

# 2: paired site bootstrap for improvement in simulated fragmentation.
fig,ax=plt.subplots(figsize=(8.5,3.35))
c=R['cross_validation']['target_robustness']['incremental_comparisons'];it=[('estático básico','basico_mas_firma_vs_estatico_basico'),('estático ampliado','ampliado_mas_firma_vs_estatico_ampliado')]
for j,(label,key) in enumerate(it):
    rec=c[key];val=rec['mean_mse_reduction'];lo,hi=rec['bootstrap_95pct_CI_mse_reduction'];ax.errorbar(val,j,xerr=[[val-lo],[hi-val]],fmt='o',color='#087e8b',capsize=6,markersize=7)
ax.axvline(0,color='#dc2626',linestyle='--',linewidth=1);ax.set_yticks([0,1],[x[0] for x in it]);ax.set_xlabel('Reducción del error cuadrático medio al añadir la firma')
ax.set_title('Los intervalos incluyen cero: no hay ventaja confirmada');ax.invert_yaxis();ax.grid(axis='x',alpha=.15)
fig.tight_layout();fig.savefig(F/'incertidumbre_fragmentacion.png');plt.close(fig)

# 3: scatter observed vs dynamic covariates colored environment.
fig,ax=plt.subplots(figsize=(7.6,4.5));d=ax.scatter(Z.o1_mean_ratio,Z.grey500_frac,s=np.clip(Z.n/3,18,60),c=Z.classic_modularity,cmap='viridis',alpha=.85,edgecolors='white',linewidth=.3)
ax.set_xlabel('Firma dinámica: media O₁ / media D₀');ax.set_ylabel('Fracción de suelo gris en 500 m');ax.set_title('Las firmas varían, pero no se alinean con la urbanización')
fig.colorbar(d,ax=ax,label='Modularidad publicada',shrink=.85);fig.tight_layout();fig.savefig(F/'firmas_y_urbanizacion.png');plt.close(fig)

# 4: independent AquaNet 12 cross validation: avoid conflating habitat prediction and simulation.
fig,ax=plt.subplots(figsize=(8.2,4.1))
scores=H['results'];names=['basico','basico_firma','estatico','estatico_firma']
for j,(key,title,c) in enumerate([('leave_one_network_out','Fuera una red','#087e8b'),('leave_one_habitat_out','Fuera un hábitat','#64748b')]):
    vals=[scores[key]['scores'][n]['R2'] for n in names]
    ax.scatter(np.arange(4)+(j-.5)*.12,vals,marker='s' if j else 'o',s=66,color=c,label=title)
ax.set_xticks(range(4),['Dos métricas','Dos + firma','Seis clásicas','Seis + firma']);ax.axhline(0,linewidth=.7,color='black',alpha=.5)
ax.set_ylabel('R² fuera de muestra');ax.set_title('AquaNet: la mejora no se mantiene al excluir un hábitat completo');ax.legend(frameon=False,loc='upper left');ax.grid(axis='y',alpha=.15)
fig.tight_layout();fig.savefig(F/'aqua_control_independiente.png');plt.close(fig)

# 5: per-network descriptive transparency of AquaNet sources
fig,ax=plt.subplots(figsize=(9.2,4.5))
biomes=['Marine','Coast','Gulf','River','Lake','Swamp'];dy={x:i for i,x in enumerate(biomes)}
for biome,g in A.groupby('biome'):
    ax.scatter(g.o1_mean_ratio,[dy[biome]]*len(g),s=g.n*2,alpha=.8,label=biome)
    for _,r in g.iterrows():ax.annotate(str(int(r.n)),(r.o1_mean_ratio,dy[biome]),xytext=(3,6),textcoords='offset points',fontsize=8)
ax.set_yticks(range(6),biomes);ax.set_xlabel('Media transformada / media original');ax.set_title('Firma dinámica en 12 redes alimentarias AquaNet');ax.invert_yaxis();ax.grid(axis='x',alpha=.15)
fig.tight_layout();fig.savefig(F/'aqua_firma_por_habitat.png');plt.close(fig)
print('Saved',len(list(F.glob('*.png'))),'figures to',F)

# 6: prospective follow-up within same 54 networks: three structural interventions.
extras=pd.read_csv(BASE/'resultados'/'alternative_fragmentation_results.csv')
targetlist=[('target_robustness','Grado original'),('target_adaptive','Grado recalculado'),('target_random','Eliminación aleatoria')]
vals=[]
for idx,(name,label) in enumerate(targetlist):
    if idx==0:
        old=R['cross_validation']['target_robustness']['scores']['estatico_ampliado']['r2_mean']
        new=R['cross_validation']['target_robustness']['scores']['ampliado_mas_firma']['r2_mean']
    else:
        old=extras.query('outcome==@name and model=="extended"').R2_cv.iloc[0]
        new=extras.query('outcome==@name and model=="extended_plus_dynamic"').R2_cv.iloc[0]
    vals.append((old,new))
fig,ax=plt.subplots(figsize=(9.1,4.1))
x=np.arange(3);wid=.31
for delta,series,label,color in [(-wid/2,0,'Estático ampliado','#64748b'),(wid/2,1,'Estático + firma','#087e8b')]:
    bar=ax.bar(x+delta,[v[series] for v in vals],width=wid,label=label,color=color)
    for b,v in zip(bar,[t[series] for t in vals]):ax.text(b.get_x()+b.get_width()/2,v+.007,f'{v:.3f}',ha='center',fontsize=10)
ax.set_ylim(0,.99);ax.set_xticks(x,[t[1] for t in targetlist]);ax.set_ylabel('R² fuera de muestra');ax.set_title('La señal positiva aparece solo en fragmentación simulada')
ax.legend(loc='upper left',frameon=False)
fig.text(.015,.01,'54 redes reconstruidas; tres reglas de eliminación de nodos sobre grafos, sin extinciones reales observadas.',fontsize=8,color='#475569')
fig.tight_layout(rect=[0,.04,1,1]);fig.savefig(F/'escenarios_fragmentacion.png');plt.close(fig)
