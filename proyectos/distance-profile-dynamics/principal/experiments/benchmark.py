#!/usr/bin/env python3
"""Deterministic, labelled evaluation of a predeclared method menu.

Labels are used only for ARI evaluation and oracle K (not for selecting T, lam,
scaling or any other parameter). The primary comparison is O^2 vs raw average
linkage. This is exploratory, not an independent held-out trial.
"""
from __future__ import annotations
import argparse
import json
import platform
from pathlib import Path
import numpy as np
import scipy
import sklearn
from scipy.spatial.distance import pdist, squareform
from sklearn.datasets import (make_blobs, make_circles, make_moons,
                               load_iris, load_wine, load_breast_cancer,
                               load_digits)
from sklearn.preprocessing import StandardScaler
from sklearn.cluster import AgglomerativeClustering, KMeans, SpectralClustering
from sklearn.metrics import adjusted_rand_score, silhouette_score
from threadpoolctl import threadpool_limits
from distprofile import operator, full_profile, anchored, multiscale

DATA_SETS=('blobs2','blobs3','circles','moons','ellipses3','xor','noise8')
METHODS=('avg_raw','complete_raw','single_raw','kmeans', 'spectral10',
         'O1','O2','O3','O5','O8','fullprofile','mix_05','mix_07','anchor_030')


def dataset(name,seed,n=120):
    if name=='blobs2':
        x,y=make_blobs(n_samples=n,centers=[[-2.5,0],[2.5,0]],cluster_std=0.9,random_state=seed)
    elif name=='blobs3':
        x,y=make_blobs(n_samples=n,centers=[[-3,0],[3,0],[0,4.5]],cluster_std=0.95,random_state=seed)
    elif name=='circles':
        x,y=make_circles(n_samples=n,noise=0.065,factor=0.46,random_state=seed)
    elif name=='moons':
        x,y=make_moons(n_samples=n,noise=0.09,random_state=seed)
    elif name=='ellipses3':
        x,y=make_blobs(n_samples=n,centers=[[-3.2,0],[3.2,0],[0,3.3]],cluster_std=0.7,random_state=seed)
        x=x @ np.array([[.6,-.5],[-.7,1.2]])
    elif name=='xor':
        x,y4=make_blobs(n_samples=n,centers=[[-2,-2],[2,2],[-2,2],[2,-2]],cluster_std=.5,random_state=seed)
        y=np.isin(y4,[0,1]).astype(int)
    elif name=='noise8':
        x,y=make_blobs(n_samples=n,centers=[[-2.5,0],[2.5,0]],cluster_std=0.7,random_state=seed)
        noise=np.random.default_rng(seed+120000).normal(size=(n,8))
        x=np.c_[x,noise]
    else: raise ValueError(name)
    return x,y


def real_data(name):
    if name=='iris':return load_iris(return_X_y=True)
    if name=='wine':return load_wine(return_X_y=True)
    if name=='breast_cancer':
        x,y=load_breast_cancer(return_X_y=True)
        idx=np.random.default_rng(2026).choice(len(x),size=220,replace=False)
        return x[idx],y[idx]
    if name=='digits01234':
        x,y=load_digits(return_X_y=True)
        idx=np.where(y<=4)[0];idx=np.random.default_rng(2026).choice(idx,size=230,replace=False)
        return x[idx],y[idx]
    raise ValueError(name)


def pred_agglomerative(d,k,linkage='average'):
    return AgglomerativeClustering(n_clusters=k,metric='precomputed',linkage=linkage).fit_predict(d)


def evaluate(x,y,*,assess_k=False):
    with threadpool_limits(limits=1):
        x=StandardScaler().fit_transform(x)
        d0=squareform(pdist(x,metric='euclidean'))
        d=d0
        traj={0:d0}
        for t in range(1,9):
            d=operator(d,validate=False)
            if t in (1,2,3,5,8): traj[t]=d
        representations={
            'avg_raw':d0,'complete_raw':d0,'single_raw':d0,
            'O1':traj[1],'O2':traj[2], 'O3':traj[3], 'O5':traj[5],'O8':traj[8],
            'fullprofile':full_profile(d0),
            'mix_05':.5*d0+.3*traj[1]+.2*traj[2],
            'mix_07':.7*d0+.2*traj[1]+.1*traj[2],
            'anchor_030':anchored(d0,lam=.30,tol=1e-8,max_iter=60),
        }
        k=len(np.unique(y))  # ORACLE K: shared by all methods, not an unsupervised K-estimator.
        scores={}
        for key,d in representations.items():
            lk={'single_raw':'single','complete_raw':'complete'}.get(key,'average')
            labels=pred_agglomerative(d,k,lk)
            scores[key]=float(adjusted_rand_score(y,labels))
        scores['kmeans']=float(adjusted_rand_score(y,KMeans(n_clusters=k,random_state=0,n_init=10).fit_predict(x)))
        try:
            labels=SpectralClustering(n_clusters=k,affinity='nearest_neighbors',n_neighbors=min(10,len(x)-1),assign_labels='kmeans',n_init=10,random_state=0).fit_predict(x)
            scores['spectral10']=float(adjusted_rand_score(y,labels))
        except Exception:
            scores['spectral10']=float('nan')
        chosen={}
        if assess_k:
            for key in ('avg_raw','O2','mix_05','anchor_030'):
                d=representations[key]
                candidates=[]
                for kt in range(2,min(7,len(y)-1)):
                    lab=pred_agglomerative(d,kt)
                    if len(set(lab))>1 and len(set(lab))<len(lab):
                        candidates.append((silhouette_score(d,lab,metric='precomputed'),kt,lab))
                if candidates:
                    _,k_sel,lab=max(candidates,key=lambda z:z[0])
                    chosen[key]={'k_elegido':int(k_sel),'ari':float(adjusted_rand_score(y,lab))}
        return scores,chosen


def boot_ci(a,b,seed=88,B=5000):
    a=np.asarray(a);b=np.asarray(b)
    finite=np.isfinite(a)&np.isfinite(b)
    v=a[finite]-b[finite]
    if len(v)<2: return None
    rng=np.random.default_rng(seed)
    sims=v[rng.integers(len(v),size=(B,len(v)))].mean(axis=1)
    return {'media':float(v.mean()), 'ic_95_remuestreo':list(map(float,np.quantile(sims,[.025,.975]))), 'n':len(v)}


def main():
    ap=argparse.ArgumentParser()
    ap.add_argument('--seeds',type=int,default=30)
    ap.add_argument('--n',type=int,default=120)
    args=ap.parse_args()
    results={'metodologia': {
        'escenarios_sinteticos':DATA_SETS,'repeticiones_por_escenario':args.seeds,'n_sintetico':args.n,
        'semillas':list(range(args.seeds)), 'k':'número real de clases, solo para comparación oráculo',
        'hiperparametros':'predefinidos, sin seleccionar el mejor mediante etiquetas',
        'preprocesamiento':'StandardScaler sin train/test: clustering transductivo',
        'metricas':['ARI, mayor mejor'],
        'validacion_k':'silueta entre 2 y 6, sin mirar etiquetas',
        'software':{'python':platform.python_version(),'numpy':np.__version__,'scipy':scipy.__version__,'sklearn':sklearn.__version__}
    },'sinteticos':{},'reales':{},'diferencias_pareadas':{}}
    all_results={}
    for name in DATA_SETS:
        runs=[];unsup=[]
        for seed in range(args.seeds):
            x,y=dataset(name,seed,args.n)
            sc,ch=evaluate(x,y,assess_k=(seed<5))
            runs.append(sc);unsup.append(ch)
        means={key:float(np.nanmean([r[key] for r in runs])) for key in METHODS}
        medians={key:float(np.nanmedian([r[key] for r in runs])) for key in METHODS}
        results['sinteticos'][name]={'n_runs':len(runs),'medias_ari':means,'medianas_ari':medians,
                                      'observaciones':runs,'seleccion_k_sin_etiquetas':unsup}
        all_results[name]=runs
        print(f"{name:<12} original {means['avg_raw']:.3f}, O2 {means['O2']:.3f}, mix05 {means['mix_05']:.3f}, anchored {means['anchor_030']:.3f}, spectral {means['spectral10']:.3f}",flush=True)
    for name in ('iris','wine','breast_cancer','digits01234'):
        x,y=real_data(name);sc,ch=evaluate(x,y,assess_k=True)
        results['reales'][name]={'n':len(x),'k':int(len(np.unique(y))), 'ari':sc,'k_silueta':ch}
        print(f'{name:<12} original {sc["avg_raw"]:.3f}, O2 {sc["O2"]:.3f}, mix05 {sc["mix_05"]:.3f}, anchored {sc["anchor_030"]:.3f}, spectral {sc["spectral10"]:.3f}',flush=True)
    for name,runs in all_results.items():
        results['diferencias_pareadas'][name]={
            method:boot_ci([r[method] for r in runs],[r['avg_raw'] for r in runs])
            for method in ('O1','O2','O3','mix_05','anchor_030','kmeans','spectral10')}
    out=Path(__file__).resolve().parents[1]/'resultados'/'benchmark.json'
    out.write_text(json.dumps(results,indent=2,ensure_ascii=False),encoding='utf-8')
    print('SAVED',out,flush=True)

if __name__=='__main__':main()
