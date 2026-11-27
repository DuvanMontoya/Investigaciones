import importlib.util
from pathlib import Path
P=Path(__file__).resolve().parent
spec=importlib.util.spec_from_file_location('g',str(P/'analisis_galileo_reproducible.py'))
g=importlib.util.module_from_spec(spec);spec.loader.exec_module(g)
import numpy as np, pandas as pd
rng=np.random.default_rng(20261027)
rows=[]
for kind, dat in g.data.groupby('type'):
    groups={i:z for i,z in dat.groupby('trial')}; trials=np.array(list(groups))
    for b in range(1000):
        take=rng.choice(trials,size=len(trials),replace=True)
        s=pd.concat([groups[i] for i in take],ignore_index=True)
        x=s.x_m.to_numpy(); y=s.t_s.to_numpy()
        f0=g.fit_model('Galileo',x,y)
        fp=g.fit_model('Potencia libre',x,y)
        rows.append(dict(tipo=kind,iteracion=b,aceleracion_modelo_galileo=f0['param']['a_m_s2'],exponente_s_t=fp['param']['exponente_s_t'],exponente_t_s=fp['param']['exponente_t_s']))
df=pd.DataFrame(rows)
df.to_csv(P/'galileo_2026_bootstrap_1000_agrupado_ensayos.csv',index=False)
for kind, sub in df.groupby('tipo'):
 print(kind)
 for col in ['aceleracion_modelo_galileo','exponente_s_t']:
    print(col,sub[col].quantile([.025,.5,.975]).tolist())
