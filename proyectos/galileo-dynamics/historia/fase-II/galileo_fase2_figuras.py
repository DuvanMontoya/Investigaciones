from pathlib import Path
import numpy as np,pandas as pd,matplotlib.pyplot as plt
p=Path(__file__).resolve().parent
raw=pd.read_csv(p/'galileo_2026_datos_originales_transcritos.csv')
geo=pd.read_csv(p/'galileo_fase2_mecanica_canaleta.csv')
preds=pd.read_csv(p/'galileo_fase2_predicciones.csv')
res=pd.read_csv(p/'galileo_fase2_modelos.csv')
plt.rcParams.update({'font.family':'DejaVu Sans','font.size':10,'axes.titlesize':12,'figure.dpi':145})
fig,ax=plt.subplots(figsize=(9.2,4.8))
sub=geo[geo.supuesto=='dos_bordes_hipoteticos']
x=np.array([0,1]);w=.29
ax.bar(x-w/2,sub.a_teorica_sin_perdidas_m_s2.to_numpy(),width=w,label='Modelo sin pérdidas (dos bordes)',color='#3a6178')
ax.bar(x+w/2,sub.a_observada_m_s2.to_numpy(),width=w,label='Estimación cinemática',color='#d39149')
ax.set_xticks(x, ['Pelota de béisbol','Pelota de ping-pong'])
ax.set_ylim(0,3.4);ax.set_ylabel('Aceleración (m/s²)')
ax.grid(axis='y',alpha=.24)
for rect in ax.patches:
    ax.text(rect.get_x()+rect.get_width()/2,rect.get_height()+.06,f'{rect.get_height():.2f}',ha='center',va='bottom',fontsize=9)
ax.legend(frameon=False,loc='upper right');fig.tight_layout();fig.savefig(p/'galileo_fase2_fig1_aceleraciones.png',dpi=170);plt.close(fig)

fig,axs=plt.subplots(1,2,figsize=(10.8,4.7),sharey=False)
for ax,obj in zip(axs,['beisbol','pingpong']):
    g=raw[(raw.type==obj)&raw.x_m.gt(0)]
    gg=preds[(preds.objeto==obj)&(preds.modelo=='Galileo')]
    for tr,h in g.groupby('trial'):
        h=h.sort_values('x_m');ax.scatter(h.x_m,h.t_s,s=16,alpha=.57,label='Observado' if tr==1 else None)
    # Solo una curva modelada para todos los grupos
    curve=gg.groupby('x_in').t_ajustado.mean().reset_index().sort_values('x_in')
    ax.plot(curve.x_in*.0254,curve.t_ajustado,'k-',lw=2,label='Galileo ajustado')
    ax.set_xlabel('Distancia (m)');ax.set_ylabel('Tiempo (s)');ax.set_title('Béisbol' if obj=='beisbol' else 'Ping-pong')
    ax.legend(frameon=False);ax.grid(alpha=.25)
fig.suptitle('Datos publicados: cinco ensayos por objeto',fontsize=13)
fig.tight_layout();fig.savefig(p/'galileo_fase2_fig2_trayectorias.png',dpi=170);plt.close(fig)

fig,axs=plt.subplots(1,2,figsize=(10.8,4.7),sharey=False)
for ax,obj in zip(axs,['beisbol','pingpong']):
    s=preds[(preds.objeto==obj)&(preds.modelo=='Galileo')].copy()
    for tr,h in s.groupby('ensayo'):
        h=h.sort_values('x_in')
        ax.plot(h.x_in,h.residuo_cv*1000,marker='o',ms=3,lw=.8,alpha=.7,label=f'Ensayo {tr}')
    ax.axhline(0,color='k',lw=.7,alpha=.8)
    ax.set_xlabel('Distancia (pulgadas)');ax.set_ylabel('Tiempo observado − predicho (ms)')
    ax.set_title('Béisbol' if obj=='beisbol' else 'Ping-pong');ax.grid(alpha=.25)
    ax.legend(ncol=2,fontsize=7,frameon=False)
fig.suptitle('Residuos de predicción fuera del ensayo entrenado',fontsize=13)
fig.tight_layout();fig.savefig(p/'galileo_fase2_fig3_residuos_cv.png',dpi=170);plt.close(fig)

fig,ax=plt.subplots(figsize=(8.9,4.9))
for i,obj in enumerate(['beisbol','pingpong']):
    g=res[res.objeto==obj]
    ax.bar(np.arange(len(g))+(-.19 if i==0 else .19),g.rmse_cv_ensayos_ms, width=.36, label='Béisbol' if i==0 else 'Ping-pong')
ax.set_xticks(np.arange(4),['Galileo','Curvatura adicional','Calibración espacial','Velocidad inicial'])
ax.set_ylabel('RMSE validación por ensayos (ms)')
ax.grid(axis='y',alpha=.24);ax.legend(frameon=False);fig.tight_layout()
fig.savefig(p/'galileo_fase2_fig4_cv.png',dpi=170);plt.close(fig)
print('Graficos generados')
