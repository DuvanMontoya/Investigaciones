"""Exploración numérica; NO forma parte de la demostración de unicidad.

Reconstruye el mismo barrido de frecuencias pequeñas que guió la investigación.
Dependencias adicionales: numpy. La salida se guarda junto a este archivo.
"""
import itertools
import json
from pathlib import Path
import numpy as np
import sympy as S
from verificar_beta_binomial import polinomios, s

a,b,c,d=S.symbols('a b c d')
Q=polinomios(a+b+c+d,b+2*c+3*d,b+c,b+c+d)[-1]
coeficientes=S.lambdify((a,b,c,d),S.Poly(Q,s).all_coeffs(),'numpy')
counts={}
ambiguous=[]
multiple=[]
for ns in itertools.product(range(11),repeat=4):
    N=sum(ns)
    if not N or ns[1]+ns[2]==0:
        continue
    t=ns[1]+2*ns[2]+3*ns[3]
    Delta=3*N*(ns[2]+3*ns[3])-t*t
    co=np.asarray(coeficientes(*ns),dtype=float)
    co=co[co!=0]
    signs=np.sign(co)
    changes=int(np.count_nonzero(signs[1:]!=signs[:-1]))
    counts[changes]=counts.get(changes,0)+1
    if (Delta<=0 and changes>0) or changes>1:
        roots=np.roots(co)
        positive=[float(r.real) for r in roots if abs(r.imag)<1e-6 and r.real>1e-8]
        ambiguous.append((ns,int(Delta),changes,positive))
        if len(positive)>1:
            multiple.append((ns,int(Delta),positive))
result={'total':sum(counts.values()),'sign_changes':counts,
        'ambiguous':ambiguous,'multiple_positive_roots':multiple,
        'status':'Exploración numérica; no es prueba universal.'}
target=Path(__file__).with_name('exploracion_frecuencias.json')
target.write_text(json.dumps(result,indent=2),encoding='utf-8')
print('Muestras:',result['total'],'Cambios de signo:',counts)
print('Casos ambiguos:',len(ambiguous),'Múltiples raíces positivas:',len(multiple))
