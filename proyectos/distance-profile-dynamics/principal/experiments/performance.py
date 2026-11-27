#!/usr/bin/env python3
"""Wall-clock comparisons; environmental, not universal hardware performance claims."""
import json,time,platform
from pathlib import Path
import numpy as np
from scipy.spatial.distance import pdist,squareform
from distprofile import operator,operator_numba


def broadcast_reference(d):
    n=len(d)
    l=np.abs(d[:,None,:]-d[None,:,:]).sum(axis=2)
    out=np.maximum((l-2*d)/(n-2),0)
    np.fill_diagonal(out,0)
    return out


def bench(fn,d,reps):
    times=[]
    for _ in range(reps):
        st=time.perf_counter();v=fn(d);times.append(time.perf_counter()-st)
    return float(np.median(times)),v


def run():
    rng=np.random.default_rng(1026)
    init=squareform(pdist(rng.normal(size=(10,3))))
    operator_numba(init)  # jit warmup (excluded from timing)
    report={'system':{'python':platform.python_version(),'cpu':platform.processor()},'benchmarks':[]}
    for n in (64,128,256,384,512,768):
        x=rng.normal(size=(n,5));d=squareform(pdist(x))
        tfast,y=bench(operator,d,5)
        tjit,yy=bench(operator_numba,d,5)
        row={'n':n,'pdist_segundos':tfast,'numba_segundos':tjit,
             'max_error_numba':float(np.max(np.abs(y-yy))),
             'broadcast_temporal_estimado_MB':round(n**3*8/1e6,2)}
        if n<=160:
            tb,yb=bench(broadcast_reference,d,3)
            row['broadcast_segundos']=tb
            row['max_error_broadcast']=float(np.max(np.abs(y-yb)))
        report['benchmarks'].append(row)
        print(row,flush=True)
    p=Path(__file__).resolve().parents[1]/'resultados'/'rendimiento.json'
    p.write_text(json.dumps(report,indent=2,ensure_ascii=False),encoding='utf-8')
if __name__=='__main__':run()
