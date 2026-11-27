"""Independent AquaNet 12-real-food-web structural robustness comparison.

Pre-selected 2 food webs per 6 habitat labels from AquaNet, all graph edges
collapsed to undirected, non-living nodes removed; NOT ecological field robustness.
Report held-out validation against the *simulated* graph-fragmentation score only.
"""
from __future__ import annotations
from pathlib import Path
import json
import numpy as np
import pandas as pd
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import Ridge
from sklearn.metrics import r2_score, mean_squared_error
from sklearn.model_selection import LeaveOneOut,LeaveOneGroupOut

ROOT=Path(__file__).resolve().parents[1]
D=pd.read_csv(ROOT/'data'/'aquanet_12_redes.csv')
assert len(D)==12 and D.biome.nunique()==6 and D.groupby('biome').size().eq(2).all()
Y=D.robustness.to_numpy()
CORE=['n','edges','density','degree_cv','components','base_meanpath']
BASIC=['density','degree_cv']
DYNAMIC=['o1_mean_ratio','o1_sd_ratio','o1_zero','o2_mean_ratio','o2_sd_ratio','o2_o1_ratio']
MODELS={'nulo':[], 'basico':BASIC, 'basico_firma':BASIC+DYNAMIC,
'estatico':CORE,'estatico_firma':CORE+DYNAMIC,'firma_sola':DYNAMIC}
RESULT={}
for splitname,cv in [('leave_one_network_out',LeaveOneOut()),('leave_one_habitat_out',LeaveOneGroupOut())]:
    predictions={}; results={}
    for name,fields in MODELS.items():
        pred=np.full(len(D),np.nan)
        for train,test in (cv.split(D,Y) if splitname=="leave_one_network_out" else cv.split(D,Y,groups=D.biome)):
            if len(fields):
                model=make_pipeline(StandardScaler(),Ridge(alpha=30))
                model.fit(D.iloc[train][fields].to_numpy(),Y[train]);pred[test]=model.predict(D.iloc[test][fields].to_numpy())
            else: pred[test]=Y[train].mean()
        assert np.isfinite(pred).all()
        predictions[name]=pred
        results[name]={'RMSE':float(np.sqrt(mean_squared_error(Y,pred))), 'R2':float(r2_score(Y,pred)),
                       'MAE':float(np.mean(abs(Y-pred))), 'per_network_predictions':pred.tolist()}
    comparisons={}
    for before,after in [('basico','basico_firma'),('estatico','estatico_firma')]:
        delta=(Y-predictions[before])**2-(Y-predictions[after])**2
        rng=np.random.default_rng(20261010)
        boot=np.array([delta[rng.integers(0,len(delta),len(delta))].mean() for _ in range(3000)])
        comparisons[f'{after}_vs_{before}']={'mean_mse_reduction':float(np.mean(delta)),
                                            'site_bootstrap_95pct_ci':np.quantile(boot,[.025,.975]).tolist()}
    RESULT[splitname]={'scores':results,'comparisons':comparisons}
(ROOT/'resultados'/'aqua_independent.json').write_text(json.dumps({'n':12,'six_habitats':D.biome.value_counts().to_dict(),
   'outcome':'SIMULATED degree-ranked removals, NOT independent field outcome','results':RESULT},indent=2,ensure_ascii=False))
for key,item in RESULT.items():
    print(key)
    for name,r in item['scores'].items():print(name,round(r['RMSE'],4),round(r['R2'],3))
    print(item['comparisons'])
