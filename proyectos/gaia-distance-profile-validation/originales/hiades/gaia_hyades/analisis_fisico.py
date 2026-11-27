#!/usr/bin/env python3
"""Gaia DR3 Hyades: physical 3D convergent-point correction and distance-profile study.

INPUT RESTRICTION (important): `data/hyades_recovered_q16.csv` is a lossy,
traceably quantised reproduction of 158 rows of an independently published
GitHub CSV derived from Gaia DR3, NOT a direct official Gaia TAP download.
For exact science, replace via official-Gaia script and verify membership.

No RUWE labels used in the distance operator, mean-velocity fit or clusters.
Outcome RUWE>1.4 is an ASTROMETRIC QUALITY FLAG, not binary truth.
"""
from __future__ import annotations
import json
from pathlib import Path
import numpy as np
import pandas as pd
from scipy.optimize import least_squares
from scipy.spatial.distance import pdist, squareform
from scipy.stats import fisher_exact
from sklearn.model_selection import StratifiedKFold
from sklearn.metrics import roc_auc_score, brier_score_loss, average_precision_score
from sklearn.linear_model import LogisticRegression
from sklearn.preprocessing import StandardScaler
from sklearn.pipeline import make_pipeline
from sklearn.covariance import MinCovDet
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

ROOT=Path(__file__).resolve().parent
DATA=ROOT/'data'/'hyades_recovered_q16.csv'
FIG=ROOT/'figures'
A=4.740470446  # km/s per (mas yr^-1)/(mas)
SEEDS=[20261020,20261021,20261022,20261023,20261024]


def profiles(d):
    """(d_1 distance profile): O(d)_ij = sum_{k not i,j}|d_ik-d_jk|/(n-2)."""
    d=np.asarray(d,float);n=d.shape[0]
    assert d.shape==(n,n) and n>=3
    output=(squareform(pdist(d,metric='cityblock'))-2*d)/(n-2)
    output=np.maximum(0,(output+output.T)/2)
    np.fill_diagonal(output,0)
    return output


def basis_vectors(ra,dec):
    ra=np.deg2rad(ra);dec=np.deg2rad(dec)
    ca,sa=np.cos(ra),np.sin(ra)
    cd,sd=np.cos(dec),np.sin(dec)
    er=np.column_stack([cd*ca,cd*sa,sd])
    ea=np.column_stack([-sa,ca,np.zeros_like(sa)])
    ed=np.column_stack([-sd*ca,-sd*sa,cd])
    assert np.allclose(np.sum(er*ea,axis=1),0,atol=1e-12)
    assert np.allclose(np.sum(er*ed,axis=1),0,atol=1e-12)
    assert np.allclose(np.sum(ea*ed,axis=1),0,atol=1e-12)
    return er,ea,ed


def corrected_velocity(df):
    """Fit one systemic Cartesian V (km/s), project exactly at each star's position.

    Tangential velocity = A * proper_motion_masyr / parallax_mas.
    Observables: 2 tangential components for every star, plus observed RV if known.
    Least-squares `soft_l1` guards against RV outliers and perturbed PM.
    This exact angular projection removes perspective from a *common* velocity,
    but does not account for velocity gradients, covariances, orbital motions.
    """
    ra,dec,plx=[df[c].to_numpy(float) for c in ['ra','dec','parallax']]
    er,ea,ed=basis_vectors(ra,dec)
    pm=df[['pmra','pmdec']].to_numpy(float)
    obs_pm=A*pm/plx[:,None]
    rv=df.radial_velocity.to_numpy(float)
    mask=np.isfinite(rv)
    design=np.vstack([ea,ed,er[mask]])
    target=np.r_[obs_pm[:,0],obs_pm[:,1],rv[mask]]
    guess=np.linalg.lstsq(design,target,rcond=None)[0]
    est=least_squares(lambda v:design@v-target,guess,loss='soft_l1',f_scale=1.0,max_nfev=600,xtol=1e-12,ftol=1e-12,gtol=1e-12)
    v=est.x
    pm_expected=plx[:,None]/A*np.column_stack([ea@v,ed@v])
    rv_expected=er@v
    residual_kms=A*(pm-pm_expected)/plx[:,None]
    coords=np.column_stack([plx,residual_kms])
    med=np.median(coords,axis=0)
    iqr=np.percentile(coords,75,axis=0)-np.percentile(coords,25,axis=0)
    iqr=np.where(iqr>1e-8,iqr,1.)
    X=(coords-med)/iqr
    return X,dict(velocity_equatorial_kms=v.tolist(),speed_kms=float(np.linalg.norm(v)),
                  n_rv_used=int(mask.sum()),median_abs_rv_residual_kms=float(np.median(np.abs(rv[mask]-rv_expected[mask]))),
                  predicted_pmra_masyr=pm_expected[:,0].tolist(), predicted_pmdec_masyr=pm_expected[:,1].tolist(),
                  mu_ra_residual_masyr=(pm[:,0]-pm_expected[:,0]).tolist(),
                  mu_dec_residual_masyr=(pm[:,1]-pm_expected[:,1]).tolist(),
                  normalized_median=med.tolist(),normalized_iqr=iqr.tolist(),
                  rv_prediction_kms=rv_expected.tolist(),residual_velocity_kms=residual_kms.tolist())


def knn_oof(d,y,fold,k=15):
    n=len(y);p=np.empty(n)
    for i in range(n):
        ix=np.flatnonzero(fold!=fold[i]); ids=ix[np.argsort(d[i,ix],kind='stable')[:k]]
        p[i]=(float(y[ids].sum())+.5)/(k+1)
    return p


def supervised_oof(X,y,fold):
    p=np.empty(len(y))
    for group in range(5):
        tr=fold!=group;ts=~tr
        model=make_pipeline(StandardScaler(),LogisticRegression(C=1.0,solver='lbfgs',max_iter=1000))
        model.fit(X[tr],y[tr]);p[ts]=model.predict_proba(X[ts])[:,1]
    return p


def scores(y,p):
    return {"auc":float(roc_auc_score(y,p)),"brier":float(brier_score_loss(y,p)),
            "average_precision":float(average_precision_score(y,p))}


def kmedoids2(d,restarts=25,seed=14,maxiter=60):
    """PAM-like alternate minimization; deterministic multiple starts, no use of outcomes."""
    n=len(d);rng=np.random.default_rng(seed)
    best=float('inf');medbest=None
    for start in range(restarts):
        med=rng.choice(n,2,replace=False)
        for it in range(maxiter):
            lbl=np.argmin(d[:,med],axis=1)
            new=med.copy()
            for k in range(2):
                members=np.flatnonzero(lbl==k)
                if members.size:
                    new[k]=members[np.argmin(d[np.ix_(members,members)].sum(axis=1))]
            if np.array_equal(new,med): break
            med=new
        cost=np.min(d[:,med],axis=1).sum()
        if cost<best:best=cost;medbest=med.copy()
    return np.argmin(d[:,medbest],axis=1),medbest,float(best)


def medoid_summary(d,df,y):
    group,med,cost=kmedoids2(d)
    stat=[]
    for c in (0,1):
        sel=(group==c)
        stat.append(dict(n=int(sel.sum()),ruwe_high=int(y[sel].sum()),prevalence=float(np.mean(y[sel])),
                         median_g=float(df.loc[sel,'phot_g_mean_mag'].median()),
                         median_color=float(df.loc[sel,'bp_rp'].median())))
    a,b=sorted(stat,key=lambda s:s['prevalence'],reverse=True)
    odds,p=fisher_exact([[a['ruwe_high'],a['n']-a['ruwe_high']],[b['ruwe_high'],b['n']-b['ruwe_high']]])
    return dict(groups=stat,medoid_ids=[str(df.iloc[int(k)].source_id) for k in med],
                enrichment_odds=float(odds),fisher_p_exploratory=float(p),labels=group.tolist())


def kNN_radius(d,k=15):
    z=np.array(d,copy=True);np.fill_diagonal(z,np.inf)
    return np.partition(z,k-1,axis=1)[:,k-1]


def create_charts(cv,groups,path):
    path.mkdir(parents=True,exist_ok=True)
    for metric in ('auc','brier'):
        fig,ax=plt.subplots(figsize=(7.0,4.0))
        for label in ('knn_original','knn_operador','logistica_3vars','logistica_5vars'):
            y=[r[label][metric] for r in cv]
            ax.plot(range(1,len(cv)+1),y,marker='o',label=label.replace('_',' '))
        ax.set(title=f'Hyades / correción 3D / validación cruzada — {metric.upper()}',xlabel='Repetición de 5 pliegues',ylabel=metric.upper())
        ax.grid(alpha=.18);ax.legend(fontsize=8)
        fig.tight_layout();fig.savefig(path/f'cv_{metric}.png',dpi=180);plt.close(fig)
    fig,ax=plt.subplots(figsize=(7.0,4.2))
    lab=['Original','Operador O1']
    vals=[]
    for key in ('original','operador'):
        g=sorted(groups[key]['groups'],key=lambda z:z['prevalence'],reverse=True)
        vals.append([v['prevalence'] for v in g])
    x=np.arange(2);w=.35
    for i,label in enumerate(['Mayor prevalencia','Menor prevalencia']):ax.bar(x+(i-.5)*w,[100*v[i] for v in vals],w,label=label)
    ax.set_xticks(x,lab);ax.set(ylabel='% RUWE >1,4',title='Concentración de anomalías (exploratoria)')
    ax.legend();fig.tight_layout();fig.savefig(path/'grupos.png',dpi=180);plt.close(fig)


def analyze(data_path=DATA,out=ROOT):
    df=pd.read_csv(data_path,dtype={'source_id':'string'})
    required=['source_id','ra','dec','parallax','pmra','pmdec','radial_velocity','ruwe','bp_rp','phot_g_mean_mag']
    assert all(c in df for c in required)
    df=df.dropna(subset=[c for c in required if c!='radial_velocity']).query('parallax>0 and bp_rp<=2').reset_index(drop=True)
    assert df.source_id.is_unique
    y=(df.ruwe.to_numpy(float)>1.4).astype(int)
    assert len(df)>50 and 0<y.sum()<len(y)
    X,phys=corrected_velocity(df)
    d0=squareform(pdist(X,'euclidean'));d1=profiles(d0)
    assert np.max(d1-d0)<1e-9 and np.min(d1)>-1e-11
    groups={key:medoid_summary(d,df,y) for key,d in [('original',d0),('operador',d1)]}
    cv=[];oofs=[]
    for seed in SEEDS:
        s=StratifiedKFold(n_splits=5,shuffle=True,random_state=seed)
        fold=np.empty(len(y),dtype=int)
        for c,(_,test) in enumerate(s.split(X,y)):fold[test]=c
        pred={'knn_original':knn_oof(d0,y,fold), 'knn_operador':knn_oof(d1,y,fold),
              'logistica_3vars':supervised_oof(X,y,fold),
              'logistica_5vars':supervised_oof(np.column_stack([X,df[['bp_rp','phot_g_mean_mag']].to_numpy(float)]),y,fold)}
        cv.append(dict(seed=seed,**{name:scores(y,p) for name,p in pred.items()}))
        oofs.append({name:p for name,p in pred.items()})
    averages={method:{metric:float(np.mean([r[method][metric] for r in cv])) for metric in ['auc','brier','average_precision']}
              for method in cv[0] if method!='seed'}
    # Per-star mean of repeated OOF predictions, then stratified paired bootstrap.
    p0=np.mean([o['knn_original'] for o in oofs],axis=0)
    p1=np.mean([o['knn_operador'] for o in oofs],axis=0)
    boot=[];rng=np.random.default_rng(20261025)
    pos=np.flatnonzero(y);neg=np.flatnonzero(1-y)
    for j in range(2000):
        ix=np.r_[rng.choice(pos,len(pos),replace=True),rng.choice(neg,len(neg),replace=True)]
        boot.append((roc_auc_score(y[ix],p1[ix])-roc_auc_score(y[ix],p0[ix]),
                     brier_score_loss(y[ix],p1[ix])-brier_score_loss(y[ix],p0[ix])))
    b=np.array(boot);delta={"auc_difference_mean_oof":float(roc_auc_score(y,p1)-roc_auc_score(y,p0)),
       "auc_bootstrap_95_percentile":np.quantile(b[:,0],[.025,.975]).tolist(),
       "brier_difference_mean_oof":float(brier_score_loss(y,p1)-brier_score_loss(y,p0)),
       "brier_bootstrap_95_percentile":np.quantile(b[:,1],[.025,.975]).tolist(),
       "bootstrap_interpretation":"Internal paired resampling of same catalog, after prior exploration; not external replication."}
    # Unsupervised anomaly rankings (not a trained probability): direct geometric contrasts.
    radial=np.linalg.norm(X,axis=1)
    controls={'robust_radial_norm':float(roc_auc_score(y,radial)),
              'k15_density_original':float(roc_auc_score(y,kNN_radius(d0,15))),
              'k15_density_operator':float(roc_auc_score(y,kNN_radius(d1,15)))}
    result={"date":"2026-10-10","dataset":"Hyades Gaia DR3 third-party derivative (quantised local extract)",
            "n":len(df),"positive_ruwe":int(y.sum()),"outcome":"ruwe > 1.4; not independently confirmed binarity",
            "features":"parallax and perspective-corrected tangential velocity (km/s); robust IQR scaling",
            "physical_model":"A * proper_motion_masyr / parallax_mas = P_alpha/P_delta dot 3D velocity; fit 3D V robustly using available Gaia RVs",
            "kinematic_fit":{k:v for k,v in phys.items() if not isinstance(v,list)},"cv":cv,"mean_metrics":averages,
            "mean_OOF_bootstrap":delta,"groups":groups,"untrained_anomaly_controls":controls,
            "sources":{
            "data":"https://github.com/nicolasbojacarojas/clusterization_project/blob/d389585ca9df95900c57159a77739924022971c8/dev/pasantia/analisis_detallado_hyades.csv",
            "commit":"d389585ca9df95900c57159a77739924022971c8",
            "blob":"030f1b42ff5bee2473d2e72a604b0d58fa983940"},
            "limitations":["No direct official Gaia TAP extraction was possible in this runtime.",
            "The available 158-row subset was transferred using lossy 16-bit quantisation; errors listed in data/packed_schema.json.",
            "Membership probability is supplied by a third-party pipeline; provenance and selection bias not independently audited.",
            "Spectroscopic binary reference labels from Torres+2026 were not available for an exhaustive source_id match.",
            "RUWE high is not a verified binary label; orbit-based confirmation still missing.",
            "Exact perspective projection assumes a single bulk velocity: no internal shear or cluster tidal models.",
            "Radial velocities from a single epoch / mean RV can be biased for binaries; soft-L1 reduces their effect, not eliminates it.",
            "Cross-validation is within one explored sample; unlabeled covariates of all stars enter the transductive distance fit.",
            "Baseline choices were originally explored in past turns; results are not confirmatory."]}
    (out/'resultados_fisicos.json').write_text(json.dumps(result,indent=2,ensure_ascii=False),encoding='utf-8')
    detail=df.copy();detail['group_original']=groups['original']['labels'];detail['group_operator']=groups['operador']['labels']
    detail['pmra_resid']=phys['mu_ra_residual_masyr'];detail['pmdec_resid']=phys['mu_dec_residual_masyr']
    detail['radial_resid_kms']=np.linalg.norm(np.array(phys['residual_velocity_kms']),axis=1)
    detail['knn_original_oof_score']=p0;detail['knn_operador_oof_score']=p1
    detail.to_csv(out/'catalogo_resultados.csv',index=False)
    create_charts(cv,groups,FIG)
    return result


def test():
    D=np.array([[0,1,2,1],[1,0,1,2],[2,1,0,1],[1,2,1,0]],float)
    E=np.array([[0,1,0,1],[1,0,1,0],[0,1,0,1],[1,0,1,0]],float)
    assert np.allclose(profiles(D),E)
    rng=np.random.default_rng(7)
    for n in [3,4,9,15]:
        X=rng.normal(size=(n,4));d=squareform(pdist(X));od=profiles(d)
        assert np.all(od<=d+1e-10)
        assert np.all(od>=-1e-10)
        assert np.all(od[:,:,None]<=od[:,None,:]+od[None,:,:]+1e-10)  # triangle via i,j,k broadcasting
    r,e,d=basis_vectors([42,132],[17,-42]);assert np.allclose(np.linalg.norm(r,axis=1),1)
    # Artificial velocity V recovers exact parameters with positive parallax, arbitrary sightlines.
    ra=np.linspace(4,120,30);dec=np.linspace(-30,30,30);r,a,b=basis_vectors(ra,dec);plx=np.linspace(2,11,30)
    V=np.array([-5.,40.,-8.]);pm=np.column_stack([a@V,b@V])*plx[:,None]/A
    trial=pd.DataFrame({'ra':ra,'dec':dec,'parallax':plx,'pmra':pm[:,0],'pmdec':pm[:,1],
                        'radial_velocity':r@V})
    _,physical=corrected_velocity(trial)
    assert np.max(np.abs(np.array(physical['velocity_equatorial_kms'])-V))<1e-5
    print('All physical modeling and metric tests passed')

if __name__=='__main__':
    test()
    r=analyze()
    print(json.dumps({'n':r['n'],'ruwe':r['positive_ruwe'],'velocity_fit':r['kinematic_fit'],
           'metrics':r['mean_metrics'],'bootstrap':r['mean_OOF_bootstrap'],
           'groups':{k:[{u:v for u,v in g.items() if u in ('n','ruwe_high','prevalence')} for g in x['groups']] for k,x in r['groups'].items()},
           'controls':r['untrained_anomaly_controls']},indent=2,ensure_ascii=False))
