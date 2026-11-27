#!/usr/bin/env python3
"""Ablation: robustness to concentric-ring radius ratio and noise."""
import json,warnings
from pathlib import Path
import numpy as np
from scipy.spatial.distance import pdist,squareform
from sklearn.preprocessing import StandardScaler
from sklearn.datasets import make_circles
from sklearn.cluster import AgglomerativeClustering,SpectralClustering
from sklearn.metrics import adjusted_rand_score
from threadpoolctl import threadpool_limits
from distprofile import operator

def run():
    factors=(.30,.40,.46,.50,.60,.70)
    noises=(.015,.035,.055,.075,.11)
    seeds=20;n=120
    rec=[]
    with threadpool_limits(limits=1):
        for f in factors:
            for noise in noises:
                s0=[];s2=[];s5=[]
                for seed in range(seeds):
                    x,y=make_circles(n_samples=n,factor=f,noise=noise,random_state=seed)
                    z=StandardScaler().fit_transform(x)
                    d=squareform(pdist(z))
                    o=operator(operator(d))
                    for mat,lst in [(d,s0),(o,s2)]:
                        pred=AgglomerativeClustering(n_clusters=2,linkage='average',metric='precomputed').fit_predict(mat)
                        lst.append(adjusted_rand_score(y,pred))
                    with warnings.catch_warnings():
                        warnings.filterwarnings('ignore',message='Graph is not fully connected')
                        pred=SpectralClustering(n_clusters=2,affinity='nearest_neighbors',n_neighbors=5,random_state=0,n_init=10).fit_predict(z)
                    s5.append(adjusted_rand_score(y,pred))
                item={'factor':f,'noise':noise,'ARI_original':float(np.mean(s0)),'ARI_O2':float(np.mean(s2)),
                      'ARI_spectral5':float(np.mean(s5)), 'repeticiones':seeds}
                rec.append(item)
                print('f=',f,'noise=',noise,'orig',round(item['ARI_original'],3),'O2',round(item['ARI_O2'],3),'spectral5',round(item['ARI_spectral5'],3),flush=True)
    p=Path(__file__).resolve().parents[1]/'resultados'/'frontera_circulos.json'
    p.write_text(json.dumps({'n':n,'factors':factors,'noises':noises,'records':rec},indent=2),encoding='utf-8')
if __name__=='__main__':run()
