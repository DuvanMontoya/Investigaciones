import importlib.util
from pathlib import Path
P=Path(__file__).resolve().parent
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
spec=importlib.util.spec_from_file_location('g',str(P/'analisis_galileo_reproducible.py'))
g=importlib.util.module_from_spec(spec);spec.loader.exec_module(g)

plt.rcParams.update({'font.family':'DejaVu Sans','figure.dpi':150,'savefig.dpi':220,'font.size':10,'axes.spines.top':False,'axes.spines.right':False})

def save(name):
    plt.grid(True,alpha=.20)
    plt.tight_layout(pad=1.2)
    plt.savefig(str(P/(name+'.png')),bbox_inches='tight')
    plt.close()

for typ, title in [('beisbol','Pelota de béisbol'),('pingpong','Pelota de ping-pong')]:
    fig,ax=plt.subplots(figsize=(8.5,4.9))
    d=g.data[g.data.type==typ]
    for trial,df in d.groupby('trial'):
        ax.scatter(df.x_m,df.t_s,s=16,alpha=.36,marker='o',label=('Observaciones: cinco recorridos' if trial==1 else None))
    x=np.linspace(.0254*6,.0254*90,400)
    if typ=='beisbol':
        list_m=['Galileo','Potencia libre','Arrastre + desfase']
    else:
        list_m=['Galileo','Potencia libre','Cosh']
    for m,sty in zip(list_m,['-','--','-.']):
        mod=g.fit_model(m,d.x_m.to_numpy(),d.t_s.to_numpy())
        ax.plot(x,mod['predict'](x),linestyle=sty,linewidth=1.8,label=m)
    if typ=='beisbol':
        theory=np.sqrt(2*x/(5/7*9.81*np.sin(np.deg2rad(24))))
        ax.plot(x,theory,linestyle=':',linewidth=1.8,label='Rodadura ideal, 24° (referencia)')
    ax.set_title('Tiempos observados y predicciones — '+title)
    ax.set_xlabel('Distancia sobre el plano (m)')
    ax.set_ylabel('Tiempo desde la liberación (s)')
    ax.legend(loc='best',fontsize=8)
    save('galileo_2026_ajustes_'+typ)

for ds, name in [(g.shelf,'plataforma'),(g.ramp,'rampa')]:
    fig,ax=plt.subplots(figsize=(7.9,4.65))
    h=ds.H_punti.to_numpy(float); d=ds.D_punti.to_numpy(float)
    ax.scatter(h,d,s=47,label='Mediciones históricas atribuidas a Galileo',zorder=3)
    x=np.linspace(70 if name=='rampa' else 250,1050,300)
    models=['Raiz de altura','Rampa geometrica'] if name=='rampa' else ['Raiz de altura','Potencia libre']
    for mod,sty in zip(models,['-','--']):
        fit,p=g.fit_hist(mod,h,d)
        ax.plot(x,p(x),linewidth=2,linestyle=sty,label=mod)
    ax.set_title('Galileo histórico: '+('rampa sin plataforma' if name=='rampa' else 'rampa y salida horizontal'))
    ax.set_xlabel('Altura de liberación H (punti)')
    ax.set_ylabel('Alcance horizontal D (punti)')
    ax.legend(fontsize=8)
    save('galileo_historico_'+name)

fig,ax=plt.subplots(figsize=(7.9,4.1))
rm=g.rome
ax.scatter(rm.s_m,rm.a_implicita_desde_reposo_m_s2,s=70)
for x,v in zip(rm.s_m,rm.a_implicita_desde_reposo_m_s2):
    ax.annotate(f'{v:.2f}',(x,v),xytext=(0,9),textcoords='offset points',ha='center',fontsize=10)
ax.set_xlim(.22,.86);ax.set_ylim(1.55,4.65)
ax.set_xlabel('Distancia publicada (m)')
ax.set_ylabel('Aceleración aparente 2s/t² (m/s²)')
ax.set_title('Auditoría de los tres promedios publicados por Roma Tre (2026)')
ax.text(.5,.02,'Interpretación condicional: tiempos acumulados desde el reposo',transform=ax.transAxes,fontsize=8,ha='center')
save('galileo_rome_tre_auditoria')
print('Graficos creados')
