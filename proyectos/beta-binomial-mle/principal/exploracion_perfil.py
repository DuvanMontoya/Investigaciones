"""Exploración numérica reproducible; no constituye una demostración.
Semilla 762061; 12 000 vectores de frecuencias. Requiere NumPy y SciPy.
"""
import numpy as np
from scipy.optimize import brentq

def pscore(p,r,n):
 a,b,c,d=n
 h=1-p+p*r;H=1-p+(1+p)*r;g=p+(1-p)*r;G=p+(2-p)*r
 return (b+c+d)/p-(a+b+c)/(1-p)-(a+b)*(1-r)/h-a*(1-r)/H+(c+d)*(1-r)/g+d*(1-r)/G

def pstar(r,n):
 if n[1]+n[2]+n[3]==0:return 0.
 if n[0]+n[1]+n[2]==0:return 1.
 return brentq(pscore,1e-13,1-1e-13,args=(r,n),xtol=1e-13)

def dr(r,n):
 p=pstar(r,n)
 a,b,c,d=n
 return (a+b)*p/(1-p+p*r)+a*(1+p)/(1-p+(1+p)*r)+(c+d)*(1-p)/(p+(1-p)*r)+d*(2-p)/(p+(2-p)*r)-(b+c)/(1-r)-sum(n)/(1+r)

def logl(r,n):
 p=pstar(r,n)
 q=np.array([(1-p)*(1-p+p*r)*(1-p+(1+p)*r),3*p*(1-p)*(1-r)*(1-p+p*r),3*p*(1-p)*(1-r)*(p+(1-p)*r),p*(p+(1-p)*r)*(p+(2-p)*r)])/(1+r)
 return np.sum(np.array(n)[np.array(n)>0]*np.log(q[np.array(n)>0]))

if __name__=='__main__':
 rng=np.random.default_rng(762061)
 rgrid=np.r_[0,np.linspace(.001,.999,140),1-1e-5,1-1e-7]
 counter=0
 for n in rng.dirichlet([.2,.2,.2,.2],size=12000):
  D=np.array([dr(r,n) for r in rgrid])
  changes=np.flatnonzero(D[1:]*D[:-1]<0)
  if len(changes)>1 or (D[0]<0 and np.max(D)>1e-9):
   print('FOUND',n,'D0',D[0], 'changes',[(rgrid[i],rgrid[i+1]) for i in changes],flush=True)
   roots=[brentq(dr,rgrid[i],rgrid[i+1],args=(n,)) for i in changes]
   print('roots',roots,'values', [(r,logl(r,n)) for r in [0,*roots]],flush=True)
   counter+=1
   if counter>=5:break
 else:print('No counterexamples',flush=True)
