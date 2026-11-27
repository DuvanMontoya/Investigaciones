"""Secondary exploratory targets: adaptive and random graph node removal.

Adaptive: remove current highest degree node at each step with deterministic tie breaks.
Random: 80 fixed-seed permutations per graph. Scores: mean largest-component
fraction / original node count after removal fractions 5,10,15,20,25,30%.
All targets are simulation outputs, NOT observed extinction or biological robustness.
"""
from pathlib import Path
import json
import numpy as np
import pandas as pd
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import Ridge
from sklearn.model_selection import KFold
from sklearn.metrics import r2_score
ROOT=Path(__file__).resolve().parents[1]
Z=pd.read_csv(ROOT/'data'/'metricas_54_sitios.csv')
T=pd.read_csv(ROOT/'data'/'fragilidad_escenarios_54.csv')
D=Z.merge(T,on='site_no',validate='one_to_one')
assert len(D)==54 and not D.isna().any().any()
STATIC_CORE=['n','edges_directed','density','degree_cv','base_components','classic_meanpath']
STATIC_STRONG=STATIC_CORE+['classic_modularity','classic_nestedness','classic_degree_skew','classic_trophic_level','classic_coherence']
DYNAMIC=['o1_mean_ratio','o1_sd_ratio','o1_zero','o2_mean_ratio','o2_sd_ratio','o2_o1_mean_ratio']
model={'core':STATIC_CORE,'core_plus_dynamic':STATIC_CORE+DYNAMIC,'extended':STATIC_STRONG,'extended_plus_dynamic':STATIC_STRONG+DYNAMIC}
seeds=[20261010+97*i for i in range(25)]
rows=[];comparisons={}
for outcome in ['target_adaptive','target_random']:
 y=D[outcome].to_numpy();preds={}
 for name,features in model.items():
  X=D[features].to_numpy();results=[];errs=[];hold=[]
  for seed in seeds:
   pr=np.full(len(D),np.nan)
   for train,test in KFold(n_splits=5,shuffle=True,random_state=seed).split(D):
    pipeline=make_pipeline(StandardScaler(),Ridge(alpha=30)).fit(X[train],y[train])
    pr[test]=pipeline.predict(X[test])
   assert np.isfinite(pr).all()
   results.append(r2_score(y,pr));errs.append(np.mean((y-pr)**2));hold.append(pr)
  rows.append({'outcome':outcome,'model':name,'R2_cv':np.mean(results),'RMSE_cv':np.mean(np.sqrt(errs))})
  preds[name]=np.stack(hold)
 rng=np.random.default_rng(20261010)
 comparisons[outcome]={}
 for basic,aug in [('core','core_plus_dynamic'),('extended','extended_plus_dynamic')]:
  per_site=(preds[basic]-y)**2
  gain=per_site.mean(axis=0)-((preds[aug]-y)**2).mean(axis=0)
  boot=np.array([np.mean(gain[rng.integers(0,len(gain),len(gain))]) for _ in range(5000)])
  comparisons[outcome][f'{aug}_vs_{basic}']={'mean_mse_reduction':float(gain.mean()),'CI95_bootstrap_sites':np.quantile(boot,[.025,.975]).tolist(),
      'site_fraction_benefit':float(np.mean(gain>0))}
res=pd.DataFrame(rows)
res.to_csv(ROOT/'resultados'/'alternative_fragmentation_results.csv',index=False)
(ROOT/'resultados'/'alternative_fragmentation_ci.json').write_text(json.dumps(comparisons,indent=2,ensure_ascii=False))
print(res.round(5).to_string(index=False))
print(json.dumps(comparisons,indent=2))
