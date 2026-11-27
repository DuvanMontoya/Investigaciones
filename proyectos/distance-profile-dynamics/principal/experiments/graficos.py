#!/usr/bin/env python3
"""Publication-style figures based only on saved JSON; no fabricated values."""
import json
from pathlib import Path
import numpy as np
import matplotlib.pyplot as plt

ROOT=Path(__file__).resolve().parents[1]
DATA=ROOT/'resultados'
FIG=ROOT/'figuras'
FIG.mkdir(exist_ok=True)


def save_figure():
    bench=json.loads((DATA/'benchmark.json').read_text())
    cases=['blobs2','blobs3','circles','moons','ellipses3','xor','noise8']
    names=['2 nubes','3 nubes','Círculos (.46)','Lunas','Elipses','XOR','Ruido +8D']
    keys=['avg_raw','O2','mix_05','anchor_030','spectral10']
    caption=['Jerárquico original','Operador: 2 pasos','Multiescala','Anclado λ=0.30','Espectral (10 vecinos)']
    x=np.arange(len(cases));width=.16
    fig,ax=plt.subplots(figsize=(11,4.7))
    for i,(key,label) in enumerate(zip(keys,caption)):
        vals=[bench['sinteticos'][c]['medias_ari'][key] for c in cases]
        ax.bar(x+(i-2)*width,vals,width,label=label)
    ax.axhline(0,color='black',lw=.6)
    ax.set_xticks(x,names,rotation=14,ha='right')
    ax.set_ylabel('Índice de Rand ajustado (ARI)')
    ax.set_ylim(-.06,1.08)
    ax.set_title('Agrupación por escenario · 30 semillas, 120 observaciones')
    ax.legend(fontsize=8,ncol=3,loc='upper center',bbox_to_anchor=(.5,-.17))
    fig.tight_layout()
    fig.savefig(FIG/'comparacion_agrupacion.png',dpi=165,bbox_inches='tight')
    plt.close(fig)

    data=json.loads((DATA/'frontera_circulos.json').read_text())
    f=data['factors']; noises=data['noises']
    for key,filename,label in [('ARI_O2','frontera_circulos_O2.png','Dos iteraciones'),
                               ('ARI_spectral5','frontera_circulos_espectral.png','Espectral (5 vecinos)')]:
        grid=np.array([[next(item[key] for item in data['records'] if item['factor']==a and item['noise']==b)
                       for a in f] for b in noises])
        fig,ax=plt.subplots(figsize=(8.3,4.6))
        img=ax.imshow(grid,vmin=0,vmax=1,aspect='auto')
        ax.set_xticks(np.arange(len(f)),[f'{a:.2f}' for a in f]);ax.set_yticks(np.arange(len(noises)),[f'{a:.3f}' for a in noises]);
        ax.set_xlabel('Relación de radios (interior / exterior)');ax.set_ylabel('Ruido gaussiano')
        ax.set_title(f'Círculos concéntricos: ARI medio · {label}')
        for (iy,ix),v in np.ndenumerate(grid):
            ax.text(ix,iy,f'{v:.2f}',ha='center',va='center',fontsize=9,color='white' if v<.4 else 'black')
        fig.colorbar(img,ax=ax,label='ARI promedio (20 semillas)')
        fig.tight_layout();fig.savefig(FIG/filename,dpi=165,bbox_inches='tight');plt.close(fig)

    data=json.loads((DATA/'rendimiento.json').read_text())
    rows=data['benchmarks'];ns=np.array([r['n'] for r in rows]); t1=np.array([r['pdist_segundos'] for r in rows]);t2=np.array([r['numba_segundos'] for r in rows]);
    fig,ax=plt.subplots(figsize=(7.8,4.5))
    ax.plot(ns,t1,'o-',label='SciPy pdist')
    ax.plot(ns,t2,'s--',label='Numba (compilado y precalentado)')
    ax.set_xlabel('Número de observaciones');ax.set_ylabel('Tiempo por transformación (segundos)')
    ax.set_title('Coste computacional: tiempo cúbico, memoria cuadrática')
    ax.legend();ax.grid(alpha=.2)
    fig.tight_layout();fig.savefig(FIG/'rendimiento.png',dpi=165,bbox_inches='tight');plt.close(fig)

    print('Gráficas generadas:')
    for f in sorted(FIG.glob('*.png')):print(f.name,f.stat().st_size)

if __name__=='__main__':save_figure()
