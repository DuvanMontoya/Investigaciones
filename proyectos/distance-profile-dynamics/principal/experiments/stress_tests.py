#!/usr/bin/env python3
"""Stress tests: circle noise, spectral neighbors, sample size, outliers, duplication.
Parameters are predeclared and not optimized on ARI; results diagnostic only.
"""
from __future__ import annotations
import json
import warnings
from pathlib import Path
import numpy as np
from scipy.spatial.distance import pdist, squareform
from sklearn.cluster import AgglomerativeClustering, SpectralClustering
from sklearn.datasets import make_circles, make_blobs, make_moons
from sklearn.preprocessing import StandardScaler
from sklearn.metrics import adjusted_rand_score
from sklearn.exceptions import ConvergenceWarning
from threadpoolctl import threadpool_limits
from distprofile import operator, multiscale, anchored, full_profile


def ag(d,k):
    return AgglomerativeClustering(n_clusters=k,linkage='average',metric='precomputed').fit_predict(d)


def spectral(X,y,neighbors):
    with warnings.catch_warnings():
        warnings.filterwarnings('ignore',message='Graph is not fully connected')
        labels=SpectralClustering(n_clusters=len(np.unique(y)),affinity='nearest_neighbors',n_neighbors=neighbors,random_state=0,n_init=10).fit_predict(X)
    return float(adjusted_rand_score(y,labels))


def scores(X,y):
    X=StandardScaler().fit_transform(X)
    D=squareform(pdist(X))
    T1=operator(D);T2=operator(T1);T3=operator(T2)
    m=multiscale(D)
    a=anchored(D,lam=.3, tol=1e-8)
    dct={'original':D,'O1':T1,'O2':T2,'O3':T3,'mix':m,'anchor':a,'fullprofile':full_profile(D)}
    vals={k:float(adjusted_rand_score(y,ag(d,len(np.unique(y))))) for k,d in dct.items()}
    for nn in (5,10,15):
        vals['spectral'+str(nn)]=spectral(X,y,nn)
    return vals


def avg_records(rec):
    return {k: float(np.mean([r[k] for r in rec])) for k in rec[0]}


def run():
    with threadpool_limits(limits=1):
        circles=[]
        for noise in (.015,.035,.055,.075,.11):
            rec=[]
            for seed in range(25):
                x,y=make_circles(n_samples=100,noise=noise,factor=.40,random_state=seed)
                rec.append(scores(x,y))
            circles.append({'noise':noise,'replicas':len(rec),'ari_media':avg_records(rec)})
            print('circles noise',noise,'O2',round(circles[-1]['ari_media']['O2'],3),'spec5',round(circles[-1]['ari_media']['spectral5'],3),flush=True)
        sample_size=[]
        for n in (60,90,120,180):
            rec=[]
            for seed in range(15):
                x,y=make_circles(n_samples=n,noise=.035,factor=.40,random_state=seed)
                rec.append(scores(x,y))
            sample_size.append({'n':n,'replicas':len(rec),'ari_media':avg_records(rec)})
            print('circles n',n,'O2',round(sample_size[-1]['ari_media']['O2'],3),'spec5',round(sample_size[-1]['ari_media']['spectral5'],3),flush=True)
        outliers=[]
        for fraction in (0,.05,.10,.20):
            rec=[]
            for seed in range(25):
                x,y=make_blobs(n_samples=100,centers=[[-2.4,0],[2.4,0]],cluster_std=.75,random_state=seed)
                rng=np.random.default_rng(10000+seed)
                nout=int(round(100*fraction))
                if nout:
                    z=rng.uniform([-10,-10],[10,10],size=(nout,2))
                    xx=np.vstack([x,z]);yy=np.r_[y,[-1]*nout]
                else: xx,yy=x,y
                xx=StandardScaler().fit_transform(xx)
                d=squareform(pdist(xx));d1=operator(d);d2=operator(d1)
                res={}
                for key,d_mat in {'raw':d,'O2':d2,'mix':.5*d+.3*d1+.2*d2,'anchor':anchored(d,lam=.3)}.items():
                    lab=ag(d_mat,2)[:len(y)]
                    res[key]=adjusted_rand_score(y,lab)
                rec.append(res)
            outliers.append({'fraction':fraction,'replicas':len(rec),'ari_media':avg_records(rec)})
            print('outliers',fraction,'ARI raw',round(outliers[-1]['ari_media']['raw'],3),'O2',round(outliers[-1]['ari_media']['O2'],3),flush=True)
        # Exact invariance under equilateral shift, for any symmetric hollow matrix.
        rng=np.random.default_rng(31)
        max_gauge_error=0
        for n in (3,4,10,30,90):
            for _ in range(60):
                z=rng.uniform(0,20,(n,n));d=(z+z.T)/2;np.fill_diagonal(d,0)
                shift=float(rng.uniform(0,300))
                dd=d+shift*(np.ones_like(d)-np.eye(n))
                max_gauge_error=max(max_gauge_error,float(np.max(np.abs(operator(d)-operator(dd)))))
        # Sensitivity to duplicate samples: profiles are transductive
        max_abs_dup=0;mean_dup=[]
        for seed in range(150):
            x,_=make_blobs(n_samples=10,centers=3,random_state=seed)
            d=squareform(pdist(x))
            d_aug=squareform(pdist(np.r_[x,x[0:1]]))
            orig=operator(d);augment=operator(d_aug)[:10,:10]
            change=np.abs(orig-augment)
            max_abs_dup=max(max_abs_dup,float(np.max(change)))
            mean_dup.append(float(np.mean(change[np.triu_indices(10,1)])))
        results={'circles_ruido':circles,'circles_tamano':sample_size,
                 'contaminacion_atipicos':outliers,
                 'invariancia_desplazamiento':{'pruebas':300,'error_maximo_absoluto':max_gauge_error},
                 'sensibilidad_duplicacion':{'casos':150,'cambio_abs_max':max_abs_dup,'cambio_abs_medio_pares':float(np.mean(mean_dup))}}
        p=Path(__file__).resolve().parents[1]/'resultados'/'estres.json'
        p.write_text(json.dumps(results,indent=2,ensure_ascii=False),encoding='utf-8')
        print('SAVED',p,flush=True)
if __name__=='__main__':run()
