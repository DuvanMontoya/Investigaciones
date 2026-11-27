#!/usr/bin/env python3
"""Transductive nearest-neighbor tests; all sample features used to build D.
Labels of held-out fold are not used; preprocessing IS transductive (explicit).
"""
from pathlib import Path
import json
import numpy as np
from scipy.spatial.distance import pdist,squareform
from sklearn.preprocessing import StandardScaler
from sklearn.model_selection import StratifiedKFold
from sklearn.neighbors import KNeighborsClassifier
from sklearn.metrics import balanced_accuracy_score
from threadpoolctl import threadpool_limits
from distprofile import operator,anchored,full_profile
from experiments.benchmark import dataset,real_data


def compute(X,y):
    X=StandardScaler().fit_transform(X)
    d0=squareform(pdist(X))
    d1=operator(d0);d2=operator(d1);d3=operator(d2)
    dst={'D0':d0,'O1':d1,'O2':d2,'O3':d3,
         'filas_L1':full_profile(d0),
         'multiescala':.5*d0+.3*d1+.2*d2,
         'anclado':anchored(d0,lam=.30)}
    for k in (3,7):
        v={key:[] for key in dst}
        for seed in range(5):
            cv=StratifiedKFold(n_splits=5,shuffle=True,random_state=seed)
            for train,test in cv.split(X,y):
                for key,d in dst.items():
                    knn=KNeighborsClassifier(n_neighbors=k,metric='precomputed',weights='uniform')
                    knn.fit(d[np.ix_(train,train)],y[train])
                    pred=knn.predict(d[np.ix_(test,train)])
                    v[key].append(float(balanced_accuracy_score(y[test],pred)))
        yield k,{key:{'media':float(np.mean(val)),'desv':float(np.std(val,ddof=1)),'n_folds':len(val)} for key,val in v.items()}


def run():
    with threadpool_limits(limits=1):
        results={'metodologia':'5 semillas x 5 folds estratificados; KNN k=3,7; TODAS las características visibles transductivamente; etiquetas test invisibles', 'datasets':{}}
        for name in ('blobs2','blobs3','circles','moons','noise8','iris','wine','breast_cancer','digits01234'):
            if name in ('iris','wine','breast_cancer','digits01234'): x,y=real_data(name)
            else:x,y=dataset(name,seed=1,n=150)
            vals={str(k):t for k,t in compute(x,y)}
            results['datasets'][name]={'n':len(y),'k_clases':len(np.unique(y)),'scores':vals}
            print(name,'KNN3 D0',round(vals['3']['D0']['media'],3),'O2',round(vals['3']['O2']['media'],3),'mix',round(vals['3']['multiescala']['media'],3),flush=True)
        p=Path(__file__).resolve().parents[1]/'resultados'/'knn.json'
        p.write_text(json.dumps(results,indent=2,ensure_ascii=False),encoding='utf-8')

if __name__=='__main__':run()
