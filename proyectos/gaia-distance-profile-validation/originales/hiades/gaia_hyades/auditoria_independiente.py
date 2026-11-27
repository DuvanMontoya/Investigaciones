#!/usr/bin/env python3
"""Evidence audit: fixed-budget classical controls and published Gaia-derived candidates.
Do NOT interpret Torniamenti Table 5 as independent ground-based confirmation.
"""
from pathlib import Path
import json
import numpy as np
import pandas as pd
from scipy.stats import fisher_exact, hypergeom
from sklearn.metrics import roc_auc_score
from sklearn.neighbors import LocalOutlierFactor
from sklearn.ensemble import IsolationForest
from scipy.spatial.distance import pdist,squareform
from analisis_fisico import corrected_velocity,profiles

ROOT=Path(__file__).resolve().parent


def compute():
    d=pd.read_csv(ROOT/'catalogo_resultados.csv',dtype={'source_id':'string'})
    ids=set((ROOT/'data'/'torniamenti_2023_tabla5_sourceids.txt').read_text().split())
    flags=d.source_id.isin(ids).to_numpy()
    labels=d.group_operator.to_numpy()
    groups=sorted(np.unique(labels))
    n=[np.sum(labels==g) for g in groups]
    smallest=groups[np.argmin(n)]
    detected=(labels==smallest)
    y=(d.ruwe>1.4).to_numpy()
    a=int((detected & flags).sum());b=int((detected & ~flags).sum())
    c=int((~detected & flags).sum());e=int((~detected & ~flags).sum())
    fisher=fisher_exact([[a,b],[c,e]])
    # Reconstruct the same unsupervised physical coordinates.
    X,_=corrected_velocity(d)
    d0=squareform(pdist(X));d1=profiles(d0)
    classical={}
    classic_scores={
       'radial_kinematics':np.linalg.norm(X,axis=1),
       'distance_to_15th_neighbor_original':np.partition(np.where(np.eye(len(d),dtype=bool),np.inf,d0),14,axis=1)[:,14],
       'distance_to_15th_neighbor_operator':np.partition(np.where(np.eye(len(d),dtype=bool),np.inf,d1),14,axis=1)[:,14],
       'LOF_15':-LocalOutlierFactor(n_neighbors=15).fit(X).negative_outlier_factor_,
       'IsolationForest_300':-IsolationForest(random_state=17,n_estimators=300,contamination='auto').fit(X).score_samples(X)
    }
    for name,score in classic_scores.items():
        order=np.argsort(-score,kind='stable')[:int(detected.sum())]
        marked=np.zeros(len(d),dtype=bool);marked[order]=True
        classical[name]={'auroc_ruwe':float(roc_auc_score(y,score)),
             'top_n':int(marked.sum()),
             'ruwe_high_in_top_n':int(np.sum(marked&y)),
             'published_candidates_in_top_n':int(np.sum(marked&flags)),
             'overlap_with_operator':int(np.sum(marked&detected)),
             'jaccard':float(np.sum(marked&detected)/np.sum(marked|detected))}
    result={'n':len(d),'n_ruwe_high':int(sum(y)),
            'operator_group_size':int(detected.sum()),'operator_group_ruwe_high':int(np.sum(detected&y)),
            'paper':'Torniamenti et al. 2023, MNRAS 524 1965, Table 5',
            'paper_description':'56 candidate binaries with excess astrometric and spectroscopic noise, not independent proven spectroscopic orbits',
            'paper_ids_total':len(ids),'paper_overlap_sample':int(flags.sum()),
            'candidate_table':{'group_27':{'in_paper':a,'not_in_paper':b},'group_123':{'in_paper':c,'not_in_paper':e}},
            'paper_odds_ratio':float(fisher.statistic),'fisher_p_exploratory':float(fisher.pvalue),
            'classical_controls':classical,
            'conclusion':'O1 group is identical to largest classical radial-kinematics outliers at budget 27: not a novel population. Literature list also uses Gaia noise.'}
    (ROOT/'auditoria_independiente.json').write_text(json.dumps(result,indent=2,ensure_ascii=False),encoding='utf8')
    d['in_Torniamenti2023_Table5']=flags
    d['operator_minority']=detected
    for name,score in classic_scores.items():d['score_'+name]=score
    d.to_csv(ROOT/'catalogo_resultados.csv',index=False)
    return result


if __name__=='__main__':
    r=compute();print(json.dumps({'counts':r['candidate_table'],'n':r['n'],'n_ruwe_high':r['n_ruwe_high'],
     'matched_classical':r['classical_controls']['radial_kinematics']},indent=2))
