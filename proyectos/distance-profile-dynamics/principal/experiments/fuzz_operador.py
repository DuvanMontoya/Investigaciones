#!/usr/bin/env python3
"""Thousands of seeded randomized invariant checks: non-metric, metric, near equilateral.
This is randomized testing, not a replacement for mathematical proofs.
"""
from pathlib import Path
import json
import numpy as np
from scipy.spatial.distance import pdist,squareform
from distprofile import operator,operator_direct,is_pseudometric


def run():
    rng=np.random.default_rng(20261009)
    counts={'disimilitudes':0,'metricas':0,'casi_equilateras':0}
    max_difference=0.; max_error_gauge=0.;max_error_scale=0.
    for kind,num in [('disimilitudes',10000),('metricas',10000),('casi_equilateras',2500)]:
        for _ in range(num):
            n=int(rng.integers(3,14))
            if kind=='disimilitudes':
                a=rng.uniform(0,5,(n,n));d=(a+a.T)/2
                np.fill_diagonal(d,0)
            elif kind=='metricas':
                dim=int(rng.integers(1,7))
                x=rng.normal(size=(n,dim));d=squareform(pdist(x))
            else:
                eps=float(10**rng.uniform(-12,-2))
                a=rng.uniform(-1,1,(n,n))
                d=np.maximum(0,(np.ones((n,n))-np.eye(n))+eps*(a+a.T)/2)
                np.fill_diagonal(d,0)
            o=operator(d)
            assert np.isfinite(o).all()
            if not is_pseudometric(o,tol=1e-9):
                raise AssertionError((kind,n,'no pseudometric'))
            if kind!='disimilitudes' and np.any(o>d+1e-11):
                raise AssertionError((kind,n,'violated monotonicity'))
            if n<=8:
                e=float(np.max(np.abs(o-operator_direct(d))))
                max_difference=max(e,max_difference)
                if e>1e-11:raise AssertionError(('reference mismatch',e))
            c=float(rng.uniform(0,100))
            ee=np.ones_like(d)-np.eye(n)
            shift_err=float(np.max(np.abs(operator(d+c*ee)-o)))
            max_error_gauge=max(max_error_gauge,shift_err)
            if shift_err>2e-12: raise AssertionError(('gauge',shift_err))
            scale=float(rng.uniform(.01,30))
            scale_err=float(np.max(np.abs(operator(d*scale)-scale*o)))
            max_error_scale=max(max_error_scale,scale_err)
            if scale_err>2e-11:raise AssertionError(('scale',scale_err))
            counts[kind]+=1
        print(kind,counts[kind],'OK',flush=True)
    results={'total':sum(counts.values()),'por_tipo':counts,
             'error_referencia_max':max_difference,'error_traslacion_max':max_error_gauge,
             'error_homogeneidad_max':max_error_scale}
    dest=Path(__file__).resolve().parents[1]/'resultados'/'fuzz.json'
    dest.write_text(json.dumps(results,indent=2),encoding='utf-8')
    print('SAVED',dest,flush=True)

if __name__=='__main__':run()
