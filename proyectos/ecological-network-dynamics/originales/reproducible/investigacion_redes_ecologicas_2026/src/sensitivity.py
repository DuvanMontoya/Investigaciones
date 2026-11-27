"""Predeclared no-hyperparameter-selection sensitivity, 54 Zurich sites."""
from pathlib import Path
import numpy as np
import pandas as pd
from sklearn.model_selection import KFold
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import Ridge
from sklearn.metrics import r2_score
ROOT=Path(__file__).resolve().parents[1]
D=pd.read_csv(ROOT/'data'/'metricas_54_sitios.csv')
core=['n','edges_directed','density','degree_cv','base_components','classic_meanpath']
strong=core+['classic_modularity','classic_nestedness','classic_degree_skew','classic_trophic_level','classic_coherence']
dyn=['o1_mean_ratio','o1_sd_ratio','o1_zero','o2_mean_ratio','o2_sd_ratio','o2_o1_mean_ratio']
variants={'core':core,'core+dynamic':core+dyn,'extended':strong,'extended+dynamic':strong+dyn}
seeds=[20261010+97*i for i in range(10)]
rows=[]
for ycol in ['grey500_frac','no2','target_robustness']:
 y=D[ycol].to_numpy()
 for alpha in [3,10,30,100,300]:
  for name,columns in variants.items():
   X=D[columns].to_numpy();res=[]
   for seed in seeds:
    pred=np.full(len(y),np.nan)
    for tr,te in KFold(n_splits=5,shuffle=True,random_state=seed).split(D):
     pipe=make_pipeline(StandardScaler(),Ridge(alpha=alpha)).fit(X[tr],y[tr]);pred[te]=pipe.predict(X[te])
    res.append(r2_score(y,pred))
   rows.append({'outcome':ycol,'alpha':alpha,'model':name,'mean_r2':np.mean(res),'sd_over_cv_seeds':np.std(res)})
out=pd.DataFrame(rows)
out.to_csv(ROOT/'resultados'/'sensitivity.csv',index=False)
for t in out.outcome.unique():
 print('\n'+t)
 p=out[out.outcome.eq(t)].pivot(index='alpha',columns='model',values='mean_r2')
 print(p.round(3).to_string())
