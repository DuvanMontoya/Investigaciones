#!/usr/bin/env python3
"""Explore conjectured optimal bound Y3/Y0 <= 1/2 for 3+1 stability.
Not a proof: sampling and global heuristic optimization only.
Feasibility parametrization: u in simplex; x_i=u_i z_i, z_i in [-1,1].
The 1D Helly property makes this a complete parametrization modulo shift.
"""
from pathlib import Path
import json
import numpy as np
from scipy.optimize import differential_evolution


def advance(x,u):
    s=np.sum(u,axis=-1,keepdims=True);X=np.sum(x,axis=-1,keepdims=True)
    xn=(X-s-x-u)/2
    y01=(np.abs(x[...,0]-x[...,1])+np.abs(u[...,0]-u[...,1]))/2
    y02=(np.abs(x[...,0]-x[...,2])+np.abs(u[...,0]-u[...,2]))/2
    y12=(np.abs(x[...,1]-x[...,2])+np.abs(u[...,1]-u[...,2]))/2
    un=np.stack([(y01+y02-y12)/2,(y01+y12-y02)/2,(y02+y12-y01)/2],axis=-1)
    return xn,un


def batch_ratio(u,z):
    x=u*z
    s0=np.sum(u,axis=-1)
    for _ in range(3):
        x,u=advance(x,u)
    return np.sum(u,axis=-1)/s0


def ratio_single(a):
    # Parameterization of simplex u1=a, u2=(1-a)*b,u3=(1-a)*(1-b)
    u=np.array([a[0],(1-a[0])*a[1],(1-a[0])*(1-a[1])])
    return batch_ratio(u,a[2:])


def run():
    rng=np.random.default_rng(90)
    total=0;best=(-1.,None)
    by_alpha={}
    for alpha in (.1,.5,1.,2.,10.):
        best_alpha=-1
        for _ in range(10):
            N=100000
            u=rng.dirichlet([alpha]*3,size=N)
            z=rng.uniform(-1,1,size=(N,3))
            val=batch_ratio(u,z)
            i=int(np.argmax(val))
            if val[i]>best_alpha: best_alpha=float(val[i])
            if val[i]>best[0]: best=(float(val[i]),(u[i].tolist(),z[i].tolist()))
            total+=N
        by_alpha[str(alpha)]=best_alpha
        print(alpha,total,'max',best_alpha,flush=True)
    def f(p):return -float(ratio_single(p))
    opt=differential_evolution(f,[(0,1),(0,1),(-1,1),(-1,1),(-1,1)],popsize=18,maxiter=450,tol=1e-12,seed=2026,polish=True)
    ratio=float(-opt.fun)
    # Evaluate exact known upper bound candidates
    extreme=[]
    for sign in [-1,1]:
        u=np.array([1.,0.,0.]); z=np.array([float(sign),0.,0.]);extreme.append(float(batch_ratio(u,z)))
    result={'repeticiones':total,'mejor_muestreo':best[0],'u_z_mejor':best[1],
           'mejor_por_alpha':by_alpha,'mejor_optimizacion':ratio,'parametros_opt':opt.x.tolist(),
           'opt_nit':int(opt.nit),'dos_extremos_analiticos':extreme,
           'advertencia':'Evidencia numérica, no prueba de q=1/2.'}
    out=Path(__file__).resolve().parents[1]/'resultados'/'optimizacion_q.json'
    out.write_text(json.dumps(result,indent=2),encoding='utf-8')
    print('Optimized max',ratio,'known extremes',extreme,'saved',out,flush=True)
if __name__=='__main__':run()
