"""Validación de ridge al retirar sitios con composiciones similares en Zúrich."""
import argparse
import csv
import math
from fractions import Fraction
from pathlib import Path
from statistics import mean
from random import Random


HERE = Path(__file__).resolve().parent
DATA = next((HERE.parent/"originales").rglob("metricas_54_sitios.csv")).parent
BASE = "n edges_directed density degree_cv base_components classic_meanpath classic_modularity classic_nestedness classic_degree_skew classic_trophic_level classic_coherence".split()
EXTRA = "o1_mean_ratio o1_sd_ratio o1_zero o2_mean_ratio o2_sd_ratio o2_o1_mean_ratio".split()
TARGETS = "target_random target_adaptive target_robustness grey500_frac no2".split()


def rows(path):
    with path.open(encoding="utf-8",newline="") as handle:
        return list(csv.DictReader(handle))


def ridge(train, test, cols, target):
    # Solve the positive-definite ridge system using Cholesky, with training-only standardization.
    n, k = len(train), len(cols)
    mu = [mean(r[c] for r in train) for c in cols]
    sig = [math.sqrt(mean((r[c]-m)**2 for r in train)) or 1 for c,m in zip(cols,mu)]
    def standardized(r):
        return [(r[c]-m)/s for c,m,s in zip(cols,mu,sig)]
    x = [standardized(r) for r in train]
    ymean = mean(r[target] for r in train)
    y = [r[target]-ymean for r in train]
    xt = list(zip(*x))
    lower = [[0.0]*k for _ in range(k)]
    for i in range(k):
        for j in range(i+1):
            g = sum(a*b for a,b in zip(xt[i],xt[j])) + 30*(i==j)
            v = g - sum(lower[i][h]*lower[j][h] for h in range(j))
            lower[i][j] = math.sqrt(v) if i==j else v/lower[j][j]
    w = [0.0]*k
    for i in range(k):
        rhs = sum(a*b for a,b in zip(xt[i],y))
        w[i] = (rhs-sum(lower[i][j]*w[j] for j in range(i)))/lower[i][i]
    for i in reversed(range(k)):
        w[i] = (w[i]-sum(lower[j][i]*w[j] for j in range(i+1,k)))/lower[i][i]
    return ymean + sum(a*b for a,b in zip(w,standardized(test)))


def compute():
    data = {int(r["site_no"]): {k:float(v) for k,v in r.items()} for r in rows(DATA/"metricas_54_sitios.csv")}
    for r in rows(DATA/"fragilidad_escenarios_54.csv"):
        data[int(r["site_no"])].update({k:float(v) for k,v in r.items()})
    similarity = {i:{} for i in data}
    for r in rows(HERE/"similitud_sitios.csv"):
        i,j = int(r["sitio_a"]),int(r["sitio_b"])
        similarity[i][j] = similarity[j][i] = Fraction(int(r["compartidos"]),int(r["union"]))
    assert len(data)==54 and all(len(a)==53 for a in similarity.values())
    for target in TARGETS:
        avg = mean(r[target] for r in data.values())
        total = sum((r[target]-avg)**2 for r in data.values())
        for mode in ("todos", "retirar_10_similares", "retirar_10_azar"):
            err = [0.0,0.0]
            for i,r in data.items():
                others = sorted(similarity[i])
                if mode=="retirar_10_similares":
                    others = sorted(others,key=lambda j:(-similarity[i][j],j))[10:]
                elif mode=="retirar_10_azar":
                    omitted = set(Random(20261127+i).sample(others,10))
                    others = [j for j in others if j not in omitted]
                train = [data[j] for j in others]
                for m,cols in enumerate((BASE, BASE+EXTRA)):
                    err[m] += (ridge(train,r,cols,target)-r[target])**2
            yield [target,mode,*[f"{1-e/total:.9f}" for e in err],f"{(err[0]-err[1])/total:.9f}"]


if __name__ == "__main__":
    parser=argparse.ArgumentParser()
    parser.add_argument("--tabla",action="store_true")
    results = list(compute())
    if parser.parse_args().tabla:
        for record in results:
            print(",".join(record))
    else:
        expected = rows(HERE/"resultados_transferencia.csv")
        assert [list(r.values()) for r in expected] == results
        print("Quince comparaciones verificadas con 54 predicciones por modelo.")
