"""Blind, predeclared ecological benchmark on 54 recovered, observed food-webs.

- Graph signatures were computed without environment covariates.
- 5-fold CV x 25 seeds uses identical folds for compared models.
- All transformations fitted inside training folds; penalty alpha=30 fixed.
- No outcome-driven tuning / model selection is performed.
"""
from __future__ import annotations
from pathlib import Path
import json
import numpy as np
import pandas as pd
from scipy.stats import spearmanr
from sklearn.model_selection import KFold
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import Ridge
from sklearn.pipeline import make_pipeline
from sklearn.metrics import r2_score, adjusted_rand_score, silhouette_score
from sklearn.cluster import KMeans

BASE=Path(__file__).resolve().parents[1]
D=pd.read_csv(BASE/'data'/'metricas_54_sitios.csv')
assert len(D)==54 and D.site_no.nunique()==54

STATIC_CORE=['n','edges_directed','density','degree_cv','base_components','classic_meanpath']
STATIC_STRONG=STATIC_CORE+['classic_modularity','classic_nestedness','classic_degree_skew','classic_trophic_level','classic_coherence']
DYNAMIC=['o1_mean_ratio','o1_sd_ratio','o1_zero','o2_mean_ratio','o2_sd_ratio','o2_o1_mean_ratio']
DYNAMIC_FULL=DYNAMIC+['o1_q90_ratio','o1_skew']

FEATURE_SETS={
 'nulo':[],
 'estatico_basico':STATIC_CORE,
 'basico_mas_firma':STATIC_CORE+DYNAMIC,
 'estatico_ampliado':STATIC_STRONG,
 'ampliado_mas_firma':STATIC_STRONG+DYNAMIC,
 'firma_sola':DYNAMIC,
}
TARGETS=['grey500_frac','no2','target_robustness']
SEEDS=[20261010+97*i for i in range(25)]
FOLDS=5
ALPHA=30.

def do_cv(target:str,features:dict[str,list[str]]=FEATURE_SETS):
    y=D[target].to_numpy()
    models={k:v for k,v in features.items()}
    preds={model:np.full((len(SEEDS),len(y)),np.nan) for model in models}
    folds_meta=[]
    for rep,seed in enumerate(SEEDS):
        folds=KFold(n_splits=FOLDS,shuffle=True,random_state=seed)
        for fold_id,(train,test) in enumerate(folds.split(D)):
            folds_meta.append({'rep':rep,'fold':fold_id,'train_site_ids':D.site_no.iloc[train].astype(int).to_list(),'test_site_ids':D.site_no.iloc[test].astype(int).to_list()})
            for model,fields in models.items():
                if len(fields)==0:
                    pred=np.repeat(np.mean(y[train]),len(test))
                else:
                    regr=make_pipeline(StandardScaler(), Ridge(alpha=ALPHA))
                    regr.fit(D[fields].to_numpy()[train],y[train])
                    pred=regr.predict(D[fields].to_numpy()[test])
                preds[model][rep,test]=pred
    assert all(np.isfinite(z).all() for z in preds.values())
    out={}
    for model,yp in preds.items():
        mse=np.mean((yp-y[None,:])**2,axis=1)
        r2=np.array([r2_score(y,p) for p in yp])
        cor=np.array([spearmanr(y,p).statistic for p in yp])
        out[model]={'rmse_mean':float(np.mean(np.sqrt(mse))), 'rmse_std_over_cv_seeds':float(np.std(np.sqrt(mse))),
                    'r2_mean':float(np.mean(r2)), 'r2_min':float(np.min(r2)), 'r2_max':float(np.max(r2)),
                    'spearman_mean':float(np.mean(cor)), 'predictions_oof_mean_per_site':np.mean(yp,axis=0).tolist()}
    # Pairwise paired loss bootstrap using per-site repeated holdout error; seed is fixed.
    boot=np.random.default_rng(20261010)
    comparisons={}
    for base,added in [('estatico_basico','basico_mas_firma'),('estatico_ampliado','ampliado_mas_firma')]:
        baseerr=np.mean((preds[base]-y)**2,axis=0)
        adderr=np.mean((preds[added]-y)**2,axis=0)
        delta=baseerr-adderr
        bootvals=np.array([np.mean(delta[boot.integers(0,len(y),len(y))]) for _ in range(5000)])
        comparisons[f'{added}_vs_{base}']={'mean_mse_reduction':float(np.mean(delta)),
             'bootstrap_95pct_CI_mse_reduction':np.quantile(bootvals,[.025,.975]).tolist(),
             'fraction_sites_with_lower_MSE':float(np.mean(delta>0)),
             'sign_comparison':'positive favors dynamic signature'}
    return out, comparisons,folds_meta

def unsupervised():
    out={}
    group_results={}
    for name,cols in [('static_core',STATIC_CORE),('dynamic_only',DYNAMIC),('static_plus_dynamic',STATIC_CORE+DYNAMIC)]:
        X=StandardScaler().fit_transform(D[cols])
        km=KMeans(n_clusters=2,n_init=60,random_state=20261010)
        labels=km.fit_predict(X)
        actual=D.grey500_frac.to_numpy()
        counts=np.bincount(labels)
        gray=[float(np.mean(actual[labels==k])) for k in range(2)]
        diff=abs(gray[0]-gray[1]);rng=np.random.default_rng(20261011)
        perms=[]
        for _ in range(5000):
            shuffle=rng.permutation(actual)
            perms.append(abs(np.mean(shuffle[labels==0])-np.mean(shuffle[labels==1])))
        p=(1+sum(x>=diff-1e-12 for x in perms))/(len(perms)+1)
        out[name]={'sizes':counts.tolist(),'means_grey500_frac':gray,'abs_diff_urban_fraction':float(diff),
           'permutation_p_two_sided_fixed_labels':p,'silhouette':float(silhouette_score(X,labels)),
           'labels_by_site':labels.astype(int).tolist()}
        group_results[name]=labels
    for n1,z1 in group_results.items():
        for n2,z2 in group_results.items():
            if n1<n2:
                out.setdefault('comparisons',{})[n1+' vs '+n2]={'ARI':float(adjusted_rand_score(z1,z2))}
    return out

def correlations():
    cols=DYNAMIC+STATIC_CORE+['classic_modularity','classic_nestedness','classic_trophic_level']
    records=[]
    for x in cols:
        for y in TARGETS:
            r,p=spearmanr(D[x],D[y]);records.append({'feature':x,'outcome':y,'rho':float(r),'p_uncorrected':float(p)})
    return records

def main():
    results={'metadata':{'n_sites':len(D),'source':'Perrelet et al. 2025, urban food webs, Github KPerrelet/Urban_food_webs',
        'dataset_reconstruction':'54/54 exact matches of published per-site species and directed-edge counts',
        'outcome_definitions':{'grey500_frac':'fraction of grey landscape in 500m buffer','no2':'annual mean concentration as recorded in source (units not revalidated)',
            'target_robustness':'mean proportion of largest connected component after removing 5%,10%,15%,20%,25%,30% highest-degree species'},
        'cv':f'{FOLDS} folds x {len(SEEDS)} fixed seeds; ridge(alpha={ALPHA}), train-fold scaling',
        'main_test':'Incremental heldout error of O1/O2 signatures against static graph descriptors; paired bootstrap over sites',
        'selection_warning':'Outcomes chosen for ecological interpretability, not selected by search for significant associations'},
        'cross_validation':{},'unsupervised':unsupervised(),'correlations':correlations()}
    for target in TARGETS:
        score,comp,folds=do_cv(target)
        results['cross_validation'][target]={'scores':score,'incremental_comparisons':comp}
    dest=BASE/'resultados'/'benchmark.json'
    dest.write_text(json.dumps(results,indent=2,ensure_ascii=False),encoding='utf8')
    rows=[]
    for y,part in results['cross_validation'].items():
        for m,score in part['scores'].items():
            rows.append({'target':y,'model':m,**{k:v for k,v in score.items() if not isinstance(v,list)}})
    pd.DataFrame(rows).to_csv(BASE/'resultados'/'comparacion_cv.csv',index=False)
    pd.DataFrame(results['correlations']).to_csv(BASE/'resultados'/'correlaciones.csv',index=False)
    print(pd.DataFrame(rows).round(4).to_string(index=False))
    print('\nIncremental 95% site-bootstrap intervals:')
    for y,p in results['cross_validation'].items():
        print(y,json.dumps(p['incremental_comparisons'],ensure_ascii=False))
    print('\nUnsupervised:',json.dumps(results['unsupervised'],ensure_ascii=False)[:2200])
    print('Files:',dest)

if __name__=='__main__':main()
