#!/usr/bin/env python3
"""Independent exact-arithmetic checker for the 3+1 three-step inequality.

Uses ONLY Python stdlib Fractions, itertools and json. No SciPy or numpy.
Checks complete sign-cell coverage and verifies rational LP dual inequalities
for every certified leaf. The certificate must have no unverified paths.
"""
from __future__ import annotations
import itertools
import json
from fractions import Fraction as F
from pathlib import Path

PERMS=list(itertools.permutations(range(3)))
ZERO=F(0);ONE=F(1);TWO=F(2)

def vec(*v):return tuple(F(x) for x in v)
def add(*items):return tuple(sum(x[i] for x in items) for i in range(5))
def minus(a,b):return tuple(a[i]-b[i] for i in range(5))
def scale(a,c):return tuple(z*c for z in a)

def initial():
    u=[vec(1,0,0,0,0),vec(0,1,0,0,0),vec(-1,-1,0,0,1)]
    x=[vec(0,0,0,0,0),vec(0,0,1,0,0),vec(0,0,0,1,0)]
    inequalities=[]
    def positive(t): inequalities.append((scale(t,-1)[:4],t[4]))
    for e in u:positive(e)
    for i in range(3):
        for j in range(i+1,3):
            positive(add(u[i],u[j],minus(x[j],x[i])))
            positive(add(u[i],u[j],minus(x[i],x[j])))
    return x,u,inequalities


def step(x,u,perm_x,perm_u):
    px=PERMS[perm_x];pu=PERMS[perm_u]
    ine=[]
    for seq,p in [(x,px),(u,pu)]:
        for i,j in zip(p[:-1],p[1:]):
            e=minus(seq[j],seq[i]);ine.append((scale(e,-1)[:4],e[4]))
    rank_x={a:i for i,a in enumerate(px)}
    rank_u={a:i for i,a in enumerate(pu)}
    d={}
    for i in range(3):
        for j in range(i+1,3):
            sx=1 if rank_x[i]>rank_x[j] else -1
            su=1 if rank_u[i]>rank_u[j] else -1
            d[i,j]=scale(add(scale(minus(x[i],x[j]),sx),scale(minus(u[i],u[j]),su)),F(1,2))
    xsum=add(*x);usum=add(*u)
    xn=[scale(minus(minus(minus(xsum,usum),x[i]),u[i]),F(1,2)) for i in range(3)]
    un=[scale(minus(add(d[0,1],d[0,2]),d[1,2]),F(1,2)),
        scale(minus(add(d[0,1],d[1,2]),d[0,2]),F(1,2)),
        scale(minus(add(d[0,2],d[1,2]),d[0,1]),F(1,2))]
    return xn,un,ine


def verify_one(path,dual):
    x,u,A=initial()
    for code in path:
        x,u,additional=step(x,u,code//6,code%6)
        A.extend(additional)
    e=scale(add(*u),2)  # Y=2 sum u, Y0=2
    lam=[ZERO]*len(A)
    for idx,num,den in dual:
        assert 0<=idx<len(A) and num>0 and den>0 and lam[idx]==0
        lam[idx]=F(num,den)
    assert len(e)==5
    # Rational LP dual: A.T lambda = e[:4], value e[-1]+b.Tlambda <=1
    for j in range(4):
        lhs=sum(A[i][0][j]*lam[i] for i in range(len(A)))
        if lhs!=e[j]:raise AssertionError(f'fallo dual variable {j} ruta {path}')
    bound=e[4]+sum(A[i][1]*lam[i] for i in range(len(A)))
    if bound>ONE:raise AssertionError(f'limite superior {bound} > 1 ruta {path}')
    return bound


def run():
    p=Path(__file__).resolve().parents[1]/'resultados'/'certificado_q_mitad.json'
    data=json.loads(p.read_text(encoding='utf-8'))
    verified=set();upper=ZERO
    for leaf in data['hojas']:
        path=tuple(leaf['path'])
        assert 1<=len(path)<=3 and all(0<=k<36 for k in path)
        assert path not in verified,'hoja repetida'
        up=verify_one(path,leaf['dual'])
        upper=max(upper,up)
        verified.add(path)
    def complete(prefix=()):
        if prefix in verified:return True
        if len(prefix)==3:return False
        return all(complete(prefix+(i,)) for i in range(36))
    assert complete(),'Hay celdas de signos sin certificar'
    assert upper<=ONE
    assert len(verified)==len(data['hojas'])
    result={'resultado':'CERTIFICADO EXACTO VÁLIDO', 'hojas':len(verified),
            'maxima_cota_superior_racional':str(upper),
            'cobertura':'Todas las ramas hasta profundidad 3, con poda mediante certificados racionales.',
            'conclusion':'Y3<=Y0/2 en el sistema local 3+1 de cuatro puntos.'}
    p2=p.with_name('verificacion_exacta.json')
    p2.write_text(json.dumps(result,indent=2,ensure_ascii=False),encoding='utf-8')
    print(json.dumps(result,ensure_ascii=False,indent=2),flush=True)

if __name__=='__main__':run()
