"""Auditoria reproducible de dinámica de perfiles y certificación por intervalos.
No afirma novedad de los resultados; numpy>=1.24.
Ejecución: python demo_certificacion.py
"""
from __future__ import annotations
import numpy as np


def O(D: np.ndarray) -> np.ndarray:
    D = np.asarray(D, dtype=float)
    n = D.shape[0]
    assert n >= 3 and D.shape == (n,n)
    assert np.allclose(D, D.T) and np.allclose(np.diag(D),0)
    R = np.zeros_like(D)
    for i in range(n):
        for j in range(i+1,n):
            R[i,j] = R[j,i] = sum(abs(D[i,k]-D[j,k])
                                      for k in range(n) if k not in (i,j))/(n-2)
    return R


def P(D: np.ndarray) -> np.ndarray:
    D = np.asarray(D, dtype=float)
    n = D.shape[0]
    R = np.zeros_like(D)
    for i in range(n):
        for j in range(i+1,n):
            R[i,j] = R[j,i] = np.mean(np.abs(D[i,:]-D[j,:]))
    return R


def intervalos_O(L: np.ndarray, U: np.ndarray):
    n = len(L)
    lb=np.zeros_like(L);ub=np.zeros_like(U)
    for i in range(n):
        for j in range(i+1,n):
            menor=[];mayor=[]
            for k in range(n):
                if k in (i,j):
                    continue
                a,b=L[i,k],U[i,k]
                c,d=L[j,k],U[j,k]
                menor.append(max(0.,a-d,c-b))
                mayor.append(max(abs(a-d),abs(b-c)))
            lb[i,j]=lb[j,i]=sum(menor)/(n-2)
            ub[i,j]=ub[j,i]=sum(mayor)/(n-2)
    return lb,ub


def main():
    D=np.array([[0,1,2,1],[1,0,1,2],[2,1,0,1],[1,2,1,0]],float)
    R=O(D); S=P(D)
    assert np.allclose(R, [[0,1,0,1],[1,0,1,0],[0,1,0,1],[1,0,1,0]])
    assert np.allclose(S, np.ones((4,4))-np.eye(4))
    assert np.allclose(R,O(R))
    assert np.allclose(S*0.5,P(S))
    assert np.allclose(P(D),0.5*D+0.5*O(D))
    print('La misma matriz original genera dos clases con O, pero cero en el límite con P.')
    print('D original:\n',D)
    print('O(D):\n',R)
    print('P(D):\n',S)

    rng=np.random.default_rng(20261010)
    for eps in (0.10,0.20,0.24,0.26):
        lo=D-eps;hi=D+eps
        np.fill_diagonal(lo,0);np.fill_diagonal(hi,0)
        lower,upper=intervalos_O(lo,hi)
        iguales=[(0,2),(1,3)]
        diferentes=[(i,j) for i in range(4) for j in range(i+1,4)
                    if (i,j) not in iguales]
        sup_ig=max(upper[i,j] for i,j in iguales)
        inf_dif=min(lower[i,j] for i,j in diferentes)
        print('eps %.2f: sup iguales %.3f, inf diferentes %.3f, certificado %s' %
              (eps,sup_ig,inf_dif, bool(sup_ig<inf_dif)))
        for _ in range(2500):
            z=rng.uniform(-eps,eps,(4,4));z=np.triu(z,1);z=z+z.T
            measured=O(D+z)
            assert np.all(measured>=lower-1e-12)
            assert np.all(measured<=upper+1e-12)
    print('Los intervalos fueron respetados por 10000 matrices perturbadas.')

if __name__ == '__main__':
    main()
