#!/usr/bin/env python3
"""Build rational dual certificates for Y3 <= (1/2)Y0 in 3+1 regime.

This search uses scipy HiGHS to discover LP solutions, then verifies every
certificate EXACTLY using fractions. The standalone verifier does not use
scipy and independently regenerates all affine recurrences/inequalities.
"""
from __future__ import annotations
import json
from fractions import Fraction as F
from pathlib import Path
import numpy as np
from scipy.optimize import linprog
from experiments.polyhedral_q import P,U,X,base_constraints,affine_step


def rat(v):
    return F(float(v)).limit_denominator(2**20)


def exact_dual(e, A, b, res):
    dual=[rat(max(0.,-float(z))) for z in res.ineqlin.marginals]
    c=[rat(z) for z in e[:4]]
    if any(sum(rat(A[i,j])*dual[i] for i in range(len(dual)))!=c[j] for j in range(4)):
        return None
    upper=rat(e[4])+sum(rat(b[i])*dual[i] for i in range(len(dual)))
    if upper>1:return None
    return [[i,int(t.numerator),int(t.denominator)] for i,t in enumerate(dual) if t], upper


def run():
    A,b=base_constraints()
    states=[(X,U,A,b,())]
    output=[];stats=[]
    for level in (1,2,3):
        nextstates=[];count=0;exact=0
        for x,u,CA,Cb,path in states:
            for i,px in enumerate(P):
                for j,pu in enumerate(P):
                    code=i*6+j
                    vv=[x[px[1]]-x[px[0]],x[px[2]]-x[px[1]],u[pu[1]]-u[pu[0]],u[pu[2]]-u[pu[1]]]
                    AA=np.vstack((CA,[-e[:4] for e in vv]));bb=np.r_[Cb,[e[4] for e in vv]]
                    xx,uu=affine_step(x,u,px,pu)
                    e=2*uu.sum(axis=0)
                    res=linprog(-e[:4],A_ub=AA,b_ub=bb,bounds=[(None,None)]*4,method='highs')
                    count+=1
                    if res.status!=0:
                        raise AssertionError(f'LP not optimal at path {path+(code,)} status={res.status}')
                    certified=exact_dual(e,AA,bb,res)
                    if certified is not None:
                        dual,upper=certified
                        output.append({'path':list(path+(code,)),'dual':dual})
                        exact+=1
                    elif level<3:
                        nextstates.append((xx,uu,AA,bb,path+(code,)))
                    else:
                        raise AssertionError(f'No exact certificate at depth3 {path+(code,)}: approx Y={float(e[:4]@res.x+e[4])}')
        stats.append({'nivel':level,'celdas':count,'certificadas_razonales':exact,'continuaciones':len(nextstates)})
        print(stats[-1],flush=True)
        states=nextstates
    artifact={'objetivo':'Y3<=Y0/2, usando normalizacion sum(u)=1; Y0=2',
              'variables':['u0','u1','x1','x2'],
              'programa_generador':'experiments/generar_certificado_exacto.py',
              'verificador_independiente':'experiments/verificar_certificado_exacto.py',
              'descripcion':'Cada hoja contiene un certificado dual racional: A^T lambda=c; lambda>=0; e0+b^Tlambda<=1.',
              'estadisticas':stats,'hojas':output}
    p=Path(__file__).resolve().parents[1]/'resultados'/'certificado_q_mitad.json'
    p.write_text(json.dumps(artifact,ensure_ascii=False,separators=(',',':')),encoding='utf-8')
    print('Saved',p,p.stat().st_size,'bytes; total certs',len(output),flush=True)

if __name__=='__main__':run()
