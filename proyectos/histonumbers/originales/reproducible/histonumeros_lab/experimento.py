"""Laboratorio reproducible: 10.000 historias racionalmente equivalentes de x*x - 1.

Uso: python experimento.py --n 10000 --out resultados --seed 2026
"""
from __future__ import annotations
import argparse
from pathlib import Path
import json
import time
from fractions import Fraction
import warnings

import numpy as np
import pandas as pd
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from scipy.stats import spearmanr, kruskal
from sklearn.cluster import MiniBatchKMeans
from sklearn.metrics import roc_auc_score
from histonumeros import H, distance, U64


def points(seed: int, offset: int) -> np.ndarray:
    rng = np.random.default_rng(seed + offset)
    ks = ([3, 5, 7, 10, 13, 16, 20, 24, 28, 32, 36, 40, 44, 48, 52]
          if offset == 1 else
          [4, 6, 9, 11, 14, 18, 22, 26, 30, 34, 38, 42, 46, 50, 51])
    p = []
    for k in ks:
        for s in (-1., 1.):
            for direction in (-1., 1.):
                p.append(s*(1.0 + direction*2.0**(-k)))
    # Puntos alejados de +/-1: mayor cobertura y evaluación externa.
    p.extend(rng.uniform(-3., 3., 28))
    return np.asarray(p, dtype=np.float64)


def base_family(x: H, rng: np.random.Generator) -> tuple[H, str]:
    family = int(rng.integers(0, 8))
    k = int(rng.choice([6, 12, 18, 24, 30, 40, 48, 50]))
    c = 2 ** k
    if family == 0: return (x*x)-1, 'directo'
    if family == 1: return (x-1)*(x+1), 'factorizado'
    if family == 2: return (1-x)*(-1-x), 'factorizado'
    if family == 3: return (x*x)+(-1), 'directo'
    if family == 4: return ((x*x)+c)-(c+1), 'cancelacion_constante'
    if family == 5: return ((x*x)-c)+(c-1), 'cancelacion_constante'
    if family == 6:
        b = 2**int(rng.choice([5, 10, 15, 20, 24]))
        return (x-b)*(x+b)+(b*b-1), 'diferencia_cuadrados'
    # Multiplicación escalada de la forma factorizada
    return ((x-1)*c)*(x+1)/c, 'factorizado_escalado'


def rewrite(t: H, x: H, rng: np.random.Generator) -> H:
    k = int(rng.choice([0, 1, 5, 12, 20, 30, 40, 50]))
    c = 2**k
    kind = int(rng.integers(0, 15))
    if kind == 0: return t + 0
    if kind == 1: return 0 + t
    if kind == 2: return t - 0
    if kind == 3: return t * 1
    if kind == 4: return t / 1
    if kind == 5: return (t + c) - c
    if kind == 6: return (t - c) + c
    if kind == 7: return (c + t) - c
    if kind == 8: return (t * c) / c
    if kind == 9: return (t / c) * c
    if kind == 10: return t + (c-c)
    if kind == 11: return t * (H.const(c)/H.const(c))
    if kind == 12: return (t + x) - x
    if kind == 13: return (x+t)-x
    positive = x*x + 1
    return (t * positive) / positive


def generate(n: int, seed: int) -> tuple[list[H], list[str]]:
    rng = np.random.default_rng(seed)
    x = H.var()
    trees, families = [], []
    used: set[H] = set()
    attempts = 0
    while len(trees) < n:
        attempts += 1
        if attempts > 50*n:
            raise RuntimeError('Generación con demasiados duplicados.')
        t, fam = base_family(x, rng)
        for _ in range(int(rng.integers(1, 6))):
            t = rewrite(t, x, rng)
        if t not in used:
            used.add(t)
            trees.append(t)
            families.append(fam)
    return trees, families


def rms(a: np.ndarray) -> float:
    a = np.asarray(a, dtype=np.longdouble)
    return float(np.sqrt(np.mean(a*a)))


def stats_quantiles(values: np.ndarray) -> dict:
    return {f'p{int(q*100)}':float(np.quantile(values,q)) for q in [0, .25, .5, .75, .90, .95, .99, 1]}


def calc(n:int, seed:int, out:Path, k_clusters:int):
    out.mkdir(parents=True, exist_ok=True)
    stamp = time.perf_counter()
    train = points(seed, 1)
    test = points(seed, 2)
    trees, families = generate(n, seed)
    # Oracle exacto mediante factorización estable sobre longdouble. Los insumos
    # son float64 exactos. Para intervalos utilizados, el error del oracle está
    # muy por debajo del ruido float64 analizado. Comprobaciones exactas abajo.
    xl_train, xl_test = train.astype(np.longdouble), test.astype(np.longdouble)
    ref_train = (xl_train-1)*(xl_train+1)
    ref_test = (xl_test-1)*(xl_test+1)

    y_train = np.empty((n,len(train)),dtype=np.float64)
    y_test = np.empty((n,len(test)),dtype=np.float64)
    r_train = np.empty(n,dtype=np.float64)
    nodes=np.empty(n,dtype=np.int32)
    operations=np.empty(n,dtype=np.int32)
    exact_failures = []
    verify_points = [Fraction(3,2),Fraction(-7,8),Fraction(5,3)]
    for i, t in enumerate(trees):
        if any(t.exact(a) != a*a-1 for a in verify_points):
            exact_failures.append(i)
        y_train[i] = t.eval64(train)
        y_test[i] = t.eval64(test)
        r_train[i] = rms(t.fragility(train))
        nodes[i] = t.size()
        operations[i] = t.operation_count()
    if exact_failures:
        raise AssertionError(f'Árboles incorrectos: {exact_failures}')
    if not np.all(np.isfinite(y_train)) or not np.all(np.isfinite(y_test)):
        raise ValueError('Algunos resultados tienen NaN/inf: revisar generación.')

    err_train = np.asarray(y_train,dtype=np.longdouble)-ref_train[None,:]
    err_test = np.asarray(y_test,dtype=np.longdouble)-ref_test[None,:]
    error_train = np.sqrt(np.mean(err_train**2,axis=1)).astype(float)
    error_test = np.sqrt(np.mean(err_test**2,axis=1)).astype(float)
    # Distancia empírica a un linaje de referencia factorizado: usa solo
    # evaluaciones float64, no necesita conocer el oracle f(x).
    x_var = H.var()
    anchor = (x_var - 1) * (x_var + 1)
    y_anchor = anchor.eval64(train).astype(np.longdouble)
    d_anchor = np.sqrt(np.mean((y_train.astype(np.longdouble) - y_anchor[None,:])**2,axis=1)).astype(float)

    # Kmeans sobre residuos originales: traslación común respecto a f(x),
    # preserva exactamente las distancias d_mu entre todas las historias.
    X = err_train.astype(np.float64)
    X = np.ascontiguousarray(X)
    km = MiniBatchKMeans(n_clusters=k_clusters, random_state=seed, n_init=3,
                         max_iter=100, batch_size=1024, reassignment_ratio=0.001)
    with warnings.catch_warnings():
        warnings.simplefilter('ignore',category=RuntimeWarning)
        clusters = km.fit_predict(X)

    df = pd.DataFrame({
        'id':np.arange(n), 'familia':families, 'nodos':nodes,
        'operaciones':operations, 'R_predicho_rms':r_train, 'd_ancla_rms':d_anchor,
        'error_entrenamiento_rms':error_train,
        'error_test_rms':error_test,
        'cluster_dmu':clusters,
        'expresion':[t.render() for t in trees],
    })
    df.to_csv(out/'linajes.csv.gz', index=False, compression='gzip')
    rng=np.random.default_rng(seed+73)
    # Algunas distancias explícitas, sin matriz N*N.
    ids = rng.choice(n, min(12,n),replace=False)
    pairs=[]
    for i in range(len(ids)-1):
        a,b=map(int,(ids[i],ids[i+1]))
        pairs.append({'id_a':a,'id_b':b,'d_mu':distance(y_train[a],y_train[b]),
                      'mismo_cluster':bool(clusters[a]==clusters[b])})

    # Evaluación contra control de complejidad E(G), sin ajustar hiperparámetros.
    label_thresh = float(np.quantile(error_test,.8))
    fragile = error_test >= label_thresh
    # No usar AUC si top-20% no es separable (muchos valores empatados).
    if np.all(fragile) or not np.any(fragile):
        aucR=aucN=None
    else:
        aucR=float(roc_auc_score(fragile,r_train))
        aucN=float(roc_auc_score(fragile,nodes))
    rhoR=float(spearmanr(r_train,error_test).statistic)
    rhoN=float(spearmanr(nodes,error_test).statistic)
    rhoAnchor=float(spearmanr(d_anchor,error_test).statistic)
    aucAnchor=float(roc_auc_score(fragile,d_anchor)) if (np.any(fragile) and not np.all(fragile)) else None
    rhoTrain=float(spearmanr(error_train,error_test).statistic)

    cls=[]
    for i in range(k_clusters):
        mask=clusters==i
        vals=error_test[mask]
        cls.append({'cluster':int(i),'cantidad':int(mask.sum()),
                    'mediana_error_test':float(np.median(vals)),
                    'p90_error_test':float(np.quantile(vals,.90)),
                    'mediana_R':float(np.median(r_train[mask])),
                    'mediana_nodos':float(np.median(nodes[mask]))})
    groups=[np.log10(error_test[clusters==i]+1e-30) for i in range(k_clusters) if np.sum(clusters==i)>1]
    if len(groups)>1:
        kw_p=float(kruskal(*groups).pvalue)
    else: kw_p=None
    overall = np.log10(error_test+1e-30)
    grand=overall.mean()
    sst=np.sum((overall-grand)**2)
    eta2=float(sum(np.sum(clusters==i)*(overall[clusters==i].mean()-grand)**2 for i in range(k_clusters))/sst) if sst else None

    # Parejas controladas: familia directa / factorizada / mala reformulación
    x=H.var()
    demos={
        'directo':x*x-1,
        'factorizado':(x-1)*(x+1),
        'desplazado':((x*x)+(2**50))-((2**50)+1),
    }
    demo_results={}
    for name,t in demos.items():
        y=t.eval64(train)
        demo_results[name]={
            'arbol':t.render(),
            'nodos':t.size(),
            'R_rms':rms(t.fragility(train)),
            'error_rms':rms(y.astype(np.longdouble)-ref_train),
            'valores_en_x1mas2^-52':float(t.eval64(np.array([1+2**-52]))[0]),
            'ideal_en_x1mas2^-52':float((np.longdouble(1+2**-52)-1)*(np.longdouble(1+2**-52)+1))
        }
    demo_results['distancias_dmu']={
        'directo_factorizado':distance(demos['directo'].eval64(train),demos['factorizado'].eval64(train)),
        'directo_desplazado':distance(demos['directo'].eval64(train),demos['desplazado'].eval64(train)),
        'factorizado_desplazado':distance(demos['factorizado'].eval64(train),demos['desplazado'].eval64(train)),
    }

    summary={
        'n':n,'seed':seed, 'puntos_entrenamiento':len(train), 'puntos_test':len(test),
        'verificacion_exacta_arboles':n,
        'unicos':len(trees),'tiempo_s':float(time.perf_counter()-stamp),
        'error_test':stats_quantiles(error_test),
        'R':stats_quantiles(r_train),
        'rho_spearman_R_vs_error_test':rhoR,
        'rho_spearman_distancia_ancla_vs_error_test':rhoAnchor,
        'rho_spearman_nodos_vs_error_test':rhoN,
        'rho_spearman_error_train_vs_error_test':rhoTrain,
        'auc_R_identificar_20pct_error_alto':aucR,
        'auc_distancia_ancla_identificar_20pct_error_alto':aucAnchor,
        'auc_nodos_identificar_20pct_error_alto':aucN,
        'umbral_error_top20pct':label_thresh,
        'clusters':cls,'kruskal_p_logerror_clusters_test':kw_p,
        'eta2_log_error_test_explicada_clusters':eta2,
        'demostraciones':demo_results,'distancias_pares':pairs,
        'advertencias':[
            'R es un modelo lineal relativo, no una cota rigurosa para cualquier cálculo.',
            'Clustering basado en resultados de entrenamiento; es exploratorio y no demuestra novedad.',
            'El oracle utiliza longdouble y forma factorizada, comprobado también en puntos racionales.',
            'Los cambios de expresión preservan identidad exacta; dominio restringido si se introduce división por cero.',
        ]}
    (out/'resumen.json').write_text(json.dumps(summary,indent=2,ensure_ascii=False),encoding='utf-8')
    (out/'puntos_entrenamiento.txt').write_text('\n'.join(map(repr,train))+'\n',encoding='utf-8')
    (out/'puntos_test.txt').write_text('\n'.join(map(repr,test))+'\n',encoding='utf-8')

    fig,ax=plt.subplots(figsize=(8,5.4),constrained_layout=True)
    ax.scatter(np.maximum(r_train,1e-35),np.maximum(error_test,1e-35),
               s=4,alpha=.15,rasterized=True)
    ax.set_xscale('log');ax.set_yscale('log')
    ax.set_xlabel('Fragilidad prevista R, RMS sobre entradas de entrenamiento')
    ax.set_ylabel('Error real, RMS sobre entradas nuevas')
    ax.set_title(f'Histonúmeros: {n:,} linajes de x²−1')
    ax.grid(alpha=.2)
    fig.savefig(out/'fragilidad_vs_error.png',dpi=165)
    plt.close(fig)

    fig,ax=plt.subplots(figsize=(8,5.4),constrained_layout=True)
    ax.scatter(nodes,np.maximum(error_test,1e-35),s=4,alpha=.15,rasterized=True)
    ax.set_yscale('log')
    ax.set_xlabel('Tamaño genealógico E(G): total de nodos')
    ax.set_ylabel('Error real, RMS sobre entradas nuevas')
    ax.set_title('Control: contar nodos frente a error numérico')
    ax.grid(alpha=.2)
    fig.savefig(out/'nodos_vs_error.png',dpi=165)
    plt.close(fig)

    fig,ax=plt.subplots(figsize=(8,5.4),constrained_layout=True)
    ordered=sorted(cls,key=lambda c:c['mediana_error_test'])
    clorder=[c['cluster'] for c in ordered]
    data=[np.log10(error_test[clusters==i]+1e-30) for i in clorder]
    ax.boxplot(data,showfliers=False,patch_artist=False)
    ax.set_xticks(np.arange(1,len(clorder)+1),[f"C{i}\nn={sum(clusters==i)}" for i in clorder])
    ax.set_ylabel('log10(Error RMS en datos externos + 10⁻³⁰)')
    ax.set_title('Agrupación por dμ: errores en entradas no usadas para agrupar')
    ax.grid(axis='y',alpha=.2)
    fig.savefig(out/'clusters_error_test.png',dpi=165)
    plt.close(fig)

    print(json.dumps({k:v for k,v in summary.items() if k in (
        'n','unicos','tiempo_s','rho_spearman_R_vs_error_test',
        'rho_spearman_distancia_ancla_vs_error_test',
        'rho_spearman_nodos_vs_error_test','rho_spearman_error_train_vs_error_test',
        'auc_R_identificar_20pct_error_alto',
        'auc_distancia_ancla_identificar_20pct_error_alto','auc_nodos_identificar_20pct_error_alto',
        'eta2_log_error_test_explicada_clusters','clusters','demostraciones')},indent=2,ensure_ascii=False))
    return summary

if __name__ == '__main__':
    p=argparse.ArgumentParser()
    p.add_argument('--n',type=int,default=10000)
    p.add_argument('--seed',type=int,default=2026)
    p.add_argument('--out',type=Path,default=Path(__file__).parent/'resultados')
    p.add_argument('--clusters',type=int,default=6)
    args=p.parse_args()
    calc(args.n,args.seed,args.out,args.clusters)
