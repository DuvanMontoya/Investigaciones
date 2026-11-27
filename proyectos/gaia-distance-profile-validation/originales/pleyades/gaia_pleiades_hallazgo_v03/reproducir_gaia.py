#!/usr/bin/env python3
"""Gaia DR3 / Pléyades: auditoría reproducible de perfiles cinemáticos.

Los datos son reales, alojados públicamente. Los resultados anteriores se
obtuvieron en la conversación con acceso al repositorio GitHub. Este programa
permite descargarlos de nuevo, generar las tablas y replicar un protocolo
interno de validación cruzada. El script puede trabajar totalmente offline si
se facilitan los dos archivos de entrada.

NO hay en este trabajo una nueva clase estelar confirmada. Nunca usa RUWE,
non_single_star ni Pb para construir las distancias.
"""
from __future__ import annotations
import argparse
import json
import re
from pathlib import Path

import numpy as np
import pandas as pd
from scipy.spatial.distance import pdist, squareform
from scipy.stats import fisher_exact
from sklearn.metrics import roc_auc_score, brier_score_loss
from sklearn.model_selection import StratifiedKFold

SOURCE_GAIA = 'https://raw.githubusercontent.com/chihuanbin/Pleiades/main/Pleiades_GAIA_ALL.csv'
SOURCE_LIU = 'https://raw.githubusercontent.com/chihuanbin/Pleiades/main/member.txt'
FROZEN_MEDOIDS = ('70125000491024128','66788291938818304')
BASE_FEATURES = ('parallax', 'pmra', 'pmdec')


def member_pbs(text: str) -> dict[str, float]:
    probs: dict[str,float] = {}
    for line in text.splitlines():
        match = re.match(r'^\s*(\d{12,18})', line)
        if not match:
            continue
        field = line[71:76].strip()
        if field:
            try:
                pb = float(field)
            except ValueError:
                continue
            if 0 <= pb <= 1:
                probs[match.group(1)] = pb
    return probs


def load_catalog(gaia_file: str|None=None, liu_file: str|None=None) -> pd.DataFrame:
    gaia = pd.read_csv(gaia_file or SOURCE_GAIA, dtype={'source_id':'string'}, low_memory=False)
    if liu_file:
        content = Path(liu_file).read_text(encoding='utf-8')
    else:
        import requests
        response=requests.get(SOURCE_LIU,timeout=90)
        response.raise_for_status()
        content=response.text
    gaia['source_id']=gaia['source_id'].astype('string').str.strip()
    gaia['Pb']=gaia['source_id'].map(member_pbs(content))
    required=['ra','dec','parallax','pmra','pmdec','bp_rp','phot_g_mean_mag','ruwe',
              'non_single_star','ipd_frac_multi_peak','ipd_gof_harmonic_amplitude',
              'visibility_periods_used','Pb']
    for column in required:
        gaia[column]=pd.to_numeric(gaia[column],errors='coerce')
    gaia=gaia.replace([np.inf,-np.inf],np.nan).dropna(subset=required)
    gaia=gaia.loc[gaia['parallax'].gt(0)].reset_index(drop=True)
    return gaia


def metric_operator(d: np.ndarray) -> np.ndarray:
    d=np.asarray(d,dtype=float)
    n=len(d)
    if n<3 or d.ndim!=2 or d.shape[1]!=n:
        raise ValueError('Se exige una matriz cuadrada con n>=3.')
    # Distancias Manhattan entre perfiles completos; restar los dos extremos.
    l1=squareform(pdist(d,metric='cityblock'))
    out=(l1-2*d)/(n-2)
    # Números negativos diminutos por cancelación en coma flotante.
    np.maximum(out,0.0,out=out)
    out=(out+out.T)/2
    np.fill_diagonal(out,0.)
    return out


def prepare_population(df: pd.DataFrame) -> tuple[pd.DataFrame,np.ndarray,np.ndarray,np.ndarray]:
    """Ajuste de tendencias LINEAL, no un modelo físico completo de perspectiva."""
    rows=df.loc[df['bp_rp'].le(2)].copy().reset_index(drop=True)
    ra0,dec0,p0=56.6,24.11,7.41
    X=np.column_stack([
        np.ones(len(rows)),
        (rows['ra'].to_numpy()-ra0)*np.cos(np.deg2rad(dec0)),
        rows['dec'].to_numpy()-dec0,
        rows['parallax'].to_numpy()-p0,
    ])
    # No se utilizan etiquetas en la regresión.
    yr=rows[['pmra','pmdec']].to_numpy(dtype=float)
    beta=np.linalg.lstsq(X,yr,rcond=None)[0]
    residual=yr-X@beta
    rows['pmra_residual']=residual[:,0]
    rows['pmdec_residual']=residual[:,1]
    coords=rows[['parallax','pmra_residual','pmdec_residual']].to_numpy(dtype=float)
    median=np.quantile(coords,.5,axis=0)
    iqr=np.quantile(coords,.75,axis=0)-np.quantile(coords,.25,axis=0)
    iqr=np.where(iqr<1e-12,1,iqr)
    standardized=(coords-median)/iqr
    d0=squareform(pdist(standardized,metric='euclidean'))
    d1=metric_operator(d0)
    return rows,d0,d1,standardized


def assign_to_medoids(d: np.ndarray, medoids: tuple[int,int]) -> np.ndarray:
    return (d[:,medoids[1]] < d[:,medoids[0]]).astype(int)


def frozen_groups(rows: pd.DataFrame,d1: np.ndarray) -> tuple[np.ndarray,tuple[int,int]]:
    positions={str(s):i for i,s in enumerate(rows['source_id'].astype(str))}
    if not all(s in positions for s in FROZEN_MEDOIDS):
        raise ValueError('No se hallaron los dos medoides originales; revisa versión y filtros de Gaia.')
    medoids=(positions[FROZEN_MEDOIDS[0]],positions[FROZEN_MEDOIDS[1]])
    groups=assign_to_medoids(d1,medoids)
    return groups,medoids


def medoids_train(d: np.ndarray, train: np.ndarray, rng: np.random.Generator,
                  restarts:int=10, max_iter:int=25)->tuple[int,int]:
    """PAM aproximado por actualización de medoides y reinicios; sin etiquetas."""
    train=np.asarray(train,dtype=int)
    best_obj=np.inf
    best=(int(train[0]),int(train[1]))
    for _ in range(restarts):
        m=train[rng.choice(len(train),size=2,replace=False)]
        for iteration in range(max_iter):
            cluster=(d[train,m[1]]<d[train,m[0]]).astype(int)
            nxt=m.copy()
            for c in (0,1):
                indices=train[cluster==c]
                if not len(indices):
                    nxt[c]=int(rng.choice(train))
                    continue
                total=d[np.ix_(indices,indices)].sum(axis=1)
                nxt[c]=int(indices[np.argmin(total)])
            if np.array_equal(nxt,m):
                break
            m=nxt
        cost=np.min(d[np.ix_(train,m)],axis=1).sum()
        if cost<best_obj:
            best_obj=float(cost)
            best=(int(m[0]),int(m[1]))
    return best


def crossvalidate(rows:pd.DataFrame,d0:np.ndarray,d1:np.ndarray,scaled:np.ndarray,
                  seeds:tuple[int,...]=(20261020,20261021,20261022)) -> dict:
    """Estratificación en RUWE; uso de etiquetas SOLO en train para la predicción.

    Atención: d0,d1 y detrending están calculados transductivamente a partir
    de TODOS los atributos. No se utiliza RUWE para la construcción de d0,d1.
    """
    labels=(rows['ruwe'].to_numpy()>1.4).astype(int)
    n=len(rows)
    radius=np.linalg.norm(scaled,axis=1)
    radial_threshold=float(np.quantile(radius,1-112/n))
    all_results=[]
    for seed in seeds:
        pred={name:np.full(n,np.nan,dtype=float) for name in
              ('original_medoids','operador_medoids','radial_clasico',
               'original_knn15','operador_knn15')}
        splitter=StratifiedKFold(n_splits=5,shuffle=True,random_state=seed)
        for tr,te in splitter.split(np.zeros(n),labels):
            rng=np.random.default_rng(seed*100+int(te[0]))
            for name,d in (('original_medoids',d0),('operador_medoids',d1)):
                m=medoids_train(d,tr,rng)
                group_train=assign_to_medoids(d[np.ix_(tr,np.arange(n))],m)
                group_test=assign_to_medoids(d[np.ix_(te,np.arange(n))],m)
                nr=np.bincount(group_train,minlength=2)
                npos=np.bincount(group_train,weights=labels[tr],minlength=2)
                rates=(npos+.5)/(nr+1)
                pred[name][te]=rates[group_test]
            side_train=(radius[tr]>=radial_threshold).astype(int)
            side_test=(radius[te]>=radial_threshold).astype(int)
            nr=np.bincount(side_train,minlength=2)
            npos=np.bincount(side_train,weights=labels[tr],minlength=2)
            pred['radial_clasico'][te]=((npos+.5)/(nr+1))[side_test]
            for name,d in (('original_knn15',d0),('operador_knn15',d1)):
                for i in te:
                    order=tr[np.argsort(d[i,tr],kind='stable')[:15]]
                    # Jeffreys-like symmetric pseudo-count for 15 neighbors
                    pred[name][i]=(labels[order].sum()+.5)/16
        metric={}
        for name,p in pred.items():
            assert np.isfinite(p).all()
            metric[name]={'AUC':float(roc_auc_score(labels,p)),
                          'Brier':float(brier_score_loss(labels,p))}
        all_results.append({'seed':seed,'metrics':metric})
    return {'folds':5,'repetitions':all_results,
            'nota':'Validación interna después de haber explorado el catálogo: no confirmatoria.'}


def evaluate_groups(rows:pd.DataFrame,group:np.ndarray) -> dict:
    y=(rows['ruwe'].to_numpy()>1.4)
    nss=(rows['non_single_star'].to_numpy()>0)
    stats=[]
    for g in [0,1]:
        mask=(group==g)
        stats.append({'id':g,'n':int(mask.sum()),'ruwe_alto':int(y[mask].sum()),
                      'nss':int(nss[mask].sum())})
    enriched=max([0,1],key=lambda j:stats[j]['ruwe_alto']/stats[j]['n'])
    other=1-enriched
    s,t=stats[enriched],stats[other]
    ruw_p=float(fisher_exact([[s['ruwe_alto'],s['n']-s['ruwe_alto']],
                             [t['ruwe_alto'],t['n']-t['ruwe_alto']]],alternative='greater').pvalue)
    nss_p=float(fisher_exact([[s['nss'],s['n']-s['nss']],
                             [t['nss'],t['n']-t['nss']]],alternative='greater').pvalue)
    return {'enriched_id':enriched,'grupos':stats,'p_unilateral_ruwe_exploratorio':ruw_p,
            'p_unilateral_nss_exploratorio':nss_p}


def candidates(rows:pd.DataFrame,group:np.ndarray,enriched:int)->pd.DataFrame:
    base=(group==enriched)&rows['ruwe'].gt(1.4)&rows['non_single_star'].eq(0)
    basic_quality=(rows['phot_g_mean_mag'].lt(19)&
                   rows['ipd_frac_multi_peak'].le(2)&
                   rows['ipd_gof_harmonic_amplitude'].lt(.1)&
                   rows['visibility_periods_used'].gt(11))
    columns=['source_id','ra','dec','bp_rp','phot_g_mean_mag','parallax','pmra','pmdec',
             'ruwe','Pb','non_single_star','ipd_frac_multi_peak',
             'ipd_gof_harmonic_amplitude','visibility_periods_used']
    return rows.loc[base&basic_quality,columns].sort_values('ruwe',ascending=False)


def selftest():
    D=np.array([[0,1,2,1],[1,0,1,2],[2,1,0,1],[1,2,1,0]],dtype=float)
    o=metric_operator(D)
    assert np.allclose(o,o.T) and np.all(o>=0)
    assert np.allclose(np.diag(o),0.)
    assert np.max(o-D)<1e-12
    assert np.isclose(o[0,2],0.) and np.isclose(o[1,3],0.)
    assert np.allclose(metric_operator(o),o)
    assert np.allclose(metric_operator(D+3*(np.ones_like(D)-np.eye(4))),o)
    X=np.array([[0,1,2,3],[1,0,1,2],[2,1,0,1],[3,2,1,0]],dtype=float)
    T=metric_operator(X)
    assert np.max(T-np.maximum(0,X))<1e-12
    print('Pruebas unitarias del operador superadas. No implica descarga de Gaia.')


def main():
    ap=argparse.ArgumentParser()
    ap.add_argument('--gaia',help='Ruta CSV Gaia DR3 ya descargada, opcional')
    ap.add_argument('--miembros',help='Ruta member.txt ya descargado, opcional')
    ap.add_argument('--salida',default='salida_gaia_v03')
    ap.add_argument('--selftest',action='store_true')
    ap.add_argument('--sin-cv',action='store_true')
    args=ap.parse_args()
    if args.selftest:
        selftest();return
    rows=load_catalog(args.gaia,args.miembros)
    sample,d0,d1,features=prepare_population(rows)
    groups,med=frozen_groups(sample,d1)
    analysis=evaluate_groups(sample,groups)
    analysis['source_files']={'gaia':SOURCE_GAIA,'liumember':SOURCE_LIU}
    analysis['n_cruzado']=len(rows)
    analysis['n_analizado']=len(sample)
    analysis['medoids']=list(FROZEN_MEDOIDS)
    analysis['median_radii']={str(k):float(np.median(np.linalg.norm(features[groups==k],axis=1))) for k in (0,1)}
    analysis['advertencia']='Los grupos y parámetros se eligieron tras exploración; no son un descubrimiento astrofísico confirmado.'
    out=Path(args.salida);out.mkdir(parents=True,exist_ok=True)
    sample['grupo']=groups
    sample['grupo_enriquecido']=groups==analysis['enriched_id']
    sample.to_csv(out/'gaia_319_clasificacion_relacional.csv',index=False)
    candidates(sample,groups,analysis['enriched_id']).to_csv(out/'candidatos_comprobacion_espectroscopica.csv',index=False)
    if not args.sin_cv:
        analysis['cross_validation']=crossvalidate(sample,d0,d1,features)
    (out/'resumen.json').write_text(json.dumps(analysis,indent=2,ensure_ascii=False))
    print(json.dumps(analysis,indent=2,ensure_ascii=False))

if __name__=='__main__':
    main()
