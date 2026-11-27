#!/usr/bin/env python3
"""Bootstrap jerarquico (trayectoria como unidad) en datos observados de 2026.
Ningun dato simulado representa nueva medicion; re-muestrea grupos empiricos.
"""
from pathlib import Path
import numpy as np
import pandas as pd
from scipy.stats import t as T
import json
p=Path(__file__).resolve().parent
raw=pd.read_csv(p/'galileo_2026_datos_originales_transcritos.csv')
raw=raw[(raw.x_m>0)&raw.t_s.notna()]
np.random.seed(20261027)
B=5000
results=[]
for typ,g in raw.groupby('type'):
    groups=[h for _,h in g.groupby('trial')]
    for b in range(B):
        sample=pd.concat([groups[i] for i in np.random.randint(0,len(groups),len(groups))])
        x=sample.x_m.to_numpy(); y=sample.t_s.to_numpy();root=np.sqrt(x)
        c=root@y/(root@root)
        a=2/(c*c)
        c2,d=np.linalg.lstsq(np.c_[root,x],y,rcond=None)[0]
        results.append({'objeto':typ,'bootstrap':b,'a_galileo_m_s2':a,'d_t_s_por_m':d,'a_local_corregida_m_s2':2/c2**2})
boots=pd.DataFrame(results)
boots.to_csv(p/'galileo_fase2_bootstrap_5000.csv',index=False)
sm=[]
for typ,g in boots.groupby('objeto'):
    for col in ['a_galileo_m_s2','d_t_s_por_m','a_local_corregida_m_s2']:
        sm.append({'objeto':typ,'parametro':col,'media_boot':g[col].mean(),'ic95_inf':g[col].quantile(.025),'ic95_sup':g[col].quantile(.975),'prob_signo_positivo_muestreo':np.mean(g[col]>0)})
pd.DataFrame(sm).to_csv(p/'galileo_fase2_bootstrap_resumen.csv',index=False)
print(pd.DataFrame(sm).to_string(index=False))
