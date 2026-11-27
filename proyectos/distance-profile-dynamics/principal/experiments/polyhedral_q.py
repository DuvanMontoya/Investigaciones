#!/usr/bin/env python3
"""Piecewise-linear, LP-based numerical enumeration for the conjecture Y3<=Y0/2.
Each sign cell uses 4 original variables, and 3+1 local formulas are affine.
WARNING: SciPy/HiGHS uses floating-point, so these results are NOT a rigorous
rational polyhedral certificate; they guide a future exact proof.
"""
import itertools, json, time
from pathlib import Path
import numpy as np
from scipy.optimize import linprog

P=list(itertools.permutations(range(3)))
# z=(u0,u1,x1,x2,1)
U=np.array([[1,0,0,0,0],[0,1,0,0,0],[-1,-1,0,0,1.]],float)
X=np.array([[0,0,0,0,0],[0,0,1,0,0],[0,0,0,1,0]],float)


def inequality_positive(expr):
    return -expr[:4],float(expr[4])


def base_constraints():
    rows=[];bs=[]
    def add(e):
        a,b=inequality_positive(e);rows.append(a);bs.append(b)
    for i in range(3):add(U[i])
    for i in range(3):
        for j in range(i+1,3):
            add(U[i]+U[j]-X[i]+X[j]);add(U[i]+U[j]+X[i]-X[j])
    return np.array(rows),np.array(bs)


def affine_step(x,u,p_x,p_u):
    sx=np.zeros(3,dtype=int);su=np.zeros(3,dtype=int)
    sx[list(p_x)]=[0,1,2];su[list(p_u)]=[0,1,2]
    sy={}
    for i in range(3):
        for j in range(i+1,3):
            a=1 if sx[i]>sx[j] else -1
            b=1 if su[i]>su[j] else -1
            sy[i,j]=(a*(x[i]-x[j])+b*(u[i]-u[j]))/2
    x_new=np.array([(x.sum(axis=0)-u.sum(axis=0)-x[i]-u[i])/2 for i in range(3)])
    u_new=np.stack([(sy[0,1]+sy[0,2]-sy[1,2])/2,
                    (sy[0,1]+sy[1,2]-sy[0,2])/2,
                    (sy[0,2]+sy[1,2]-sy[0,1])/2])
    return x_new,u_new


def max_y(x,u,A,b):
    # Y=2 sum u for 3 group, maximize under A z<=b
    e=2*u.sum(axis=0)
    res=linprog(-e[:4],A_ub=A,b_ub=b,bounds=[(None,None)]*4,method='highs',options={'dual_feasibility_tolerance':1e-8,'primal_feasibility_tolerance':1e-8})
    if res.status==2:return None
    if res.status!=0:
        raise RuntimeError('LP status='+str(res.status)+' '+str(res.message))
    return float(e[:4]@res.x + e[4])


def run():
    A,b=base_constraints()
    states=[(X,U,A,b)]
    stats={'layer0':{'states':1,'max_Y':2.0}}
    started=time.monotonic(); global_max=0; checked=0
    for level in (1,2,3):
        nextstates=[];child_count=0;pruned=0;feasible=0;maxv=0
        for x,u,CA,Cb in states:
            for px in P:
                for pu in P:
                    child_count+=1
                    v=[x[px[1]]-x[px[0]],x[px[2]]-x[px[1]],u[pu[1]]-u[pu[0]],u[pu[2]]-u[pu[1]]]
                    coeff=np.array([-g[:4] for g in v]);base=np.array([float(g[4]) for g in v])
                    AA=np.vstack([CA,coeff]);bb=np.r_[Cb,base]
                    xn,un=affine_step(x,u,px,pu)
                    ub=max_y(xn,un,AA,bb)
                    if ub is None:continue
                    feasible+=1;maxv=max(maxv,ub)
                    if ub <=1+1e-7:
                        pruned+=1
                    elif level<3:
                        nextstates.append((xn,un,AA,bb))
                    else:
                        global_max=max(global_max,ub)
        stats['layer'+str(level)]={'candidate_cells':child_count,'feasible_cells':feasible,'pruned_cells':pruned,
                                    'retained_cells':len(nextstates),'max_Y':maxv,'seconds_elapsed':round(time.monotonic()-started,2)}
        print(stats['layer'+str(level)],flush=True)
        states=nextstates
    stats['conclusion']={'maximum_Y3_lp':stats['layer3']['max_Y'],'target_Y0/2':1.0,
          'numerically_verified':stats['layer3']['max_Y']<1+1e-6,
          'method':'floating-point LP enumeration; proof would require rational certificate'}
    dest=Path(__file__).resolve().parents[1]/'resultados'/'certificado_polyhedral_numerico.json'
    dest.write_text(json.dumps(stats,indent=2),encoding='utf-8')
    print('SAVED',dest,flush=True)
if __name__=='__main__':run()
