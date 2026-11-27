"""Probe whether LP dual multipliers for q<=1/2 can be rationally verified."""
from fractions import Fraction as F
import numpy as np
from scipy.optimize import linprog
from experiments.polyhedral_q import P,U,X,base_constraints,affine_step

def rat(a):return F(float(a)).limit_denominator(2**18)

def cert(x,u,A,b):
    e=2*u.sum(axis=0)
    res=linprog(-e[:4],A_ub=A,b_ub=b,bounds=[(None,None)]*4,method='highs')
    if res.status!=0:return None,False
    if float(e[:4]@res.x+e[-1]) > 1+1e-7: return None,True
    lmb=[rat(max(0.,-z)) for z in res.ineqlin.marginals]
    c=[rat(v) for v in e[:4]]
    dual=[sum(rat(A[i,j])*lmb[i] for i in range(len(lmb))) for j in range(4)]
    bound=rat(e[4])+sum(rat(b[i])*lmb[i] for i in range(len(lmb)))
    exact=all(dual[j]==c[j] for j in range(4)) and bound<=1
    return (exact,bound,list((i,str(lmb[i])) for i in range(len(lmb)) if lmb[i]>0)),True

def run():
    A,b=base_constraints(); states=[(X,U,A,b)];fails=[];stats=[];certs=[]
    for level in (1,2,3):
        nextstates=[];total=0;accepted=0
        for x,u,AA,bb in states:
            for pi,px in enumerate(P):
                for qi,pu in enumerate(P):
                    v=[x[px[1]]-x[px[0]],x[px[2]]-x[px[1]],u[pu[1]]-u[pu[0]],u[pu[2]]-u[pu[1]]]
                    AA2=np.vstack([AA,[-g[:4] for g in v]]);bb2=np.r_[bb,[g[4] for g in v]]
                    xn,un=affine_step(x,u,px,pu)
                    total+=1
                    cert_obj,solved=cert(xn,un,AA2,bb2)
                    if cert_obj is not None:
                        if cert_obj[0]:accepted+=1
                        else:fails.append((level,pi,qi,cert_obj[1],cert_obj[2]));nextstates.append((xn,un,AA2,bb2))
                    elif solved:
                        if level<3:nextstates.append((xn,un,AA2,bb2))
                        else:fails.append((level,pi,qi,'UB>1',[]))
                    else:fails.append((level,pi,qi,'INFEASIBLE?',[]))
        print(level,'total',total,'exact certificates',accepted,'failing',len(fails),'next',len(nextstates),flush=True)
        states=nextstates
    print('failure examples',fails[:5])

if __name__=='__main__':run()
