"""Controles independientes de identidades y cotas de la construcción.

Las identidades simbólicas apoyan la revisión. Los barridos numéricos no
sustituyen la demostración para todos los argumentos.
"""
from __future__ import annotations
import json
from pathlib import Path
import sympy as sp
from emv_global import Data, GlobalContour

x=sp.symbols('x',positive=True)
s=sp.Function('S')(x)
b=sp.Function('B')(x)
w=sp.Function('w')(x)
d=sp.diff(s,x)
e=sp.diff(s,x,2)
a=sp.sqrt(s*s+x*x*d*d)
ap=(s*d+x*d*d+x*x*d*e)/a
den=a+x*x*b
h=x*w*a/den
candidate=(w+x*sp.diff(w,x))*a/den+x*w*(ap*den-a*(ap+2*x*b+x*x*sp.diff(b,x)))/den**2
assert sp.simplify(sp.diff(h,x)-candidate)==0

r,mu,c,y=sp.symbols('r mu c y')
score_rational=mu/r-c/(r*(r+1))
assert sp.factor(score_rational*r*(r+1)-(mu*(r+1)-c))==0
u=sp.symbols('u')
E=score_rational.subs(r,mu/(u-1))
assert sp.simplify(E-((mu-c)/mu*(u-1)+c*(u-1)/(mu+u-1)))==0

out={'symbolic_height_derivative':True,'symbolic_012_change_of_variable':True,'sampled_checks':[]}
for counts in [{0:2,2:1},{0:1,1:1,7:1},{2:2,10:1},{0:5801,1:2398,2:1801}]:
    co=GlobalContour(Data.from_counts(counts),55)
    m=co.m
    max_bound_ratio=m.mpf(0)
    min_height_ratio=m.inf
    max_derivative_error=m.mpf(0)
    for k in range(1,20):
        t=m.mpf(k)/20
        x0=co.lo*m.exp(co.logratio*t)
        hh,hp=co.geometry(x0)
        max_derivative_error=max(max_derivative_error,abs(m.diff(lambda xx:co.geometry(xx)[0],x0)-hp))
        assert hh>0 and hh<x0
        min_height_ratio=min(min_height_ratio,hh/x0)
        bb,_=co.bound(x0)
        for multiple in ['0','0.1','1','10','100']:
            yy=x0*m.mpf(multiple)
            max_bound_ratio=max(max_bound_ratio,abs(co.second(m.mpc(x0,yy)))/bb)
        for multiple in ['0.01','0.2','0.9','1']:
            yy=hh*m.mpf(multiple)
            aa=m.sqrt(co.score(x0)**2+x0**2*co.deriv(x0)**2)
            assert abs(co.score(m.mpc(x0,yy)))>aa*yy/(2*x0)
    assert max_bound_ratio<=1
    out['sampled_checks'].append({'counts':counts,'max_abs_S_second_over_B':m.nstr(max_bound_ratio,16),
           'min_h_over_x_on_grid':m.nstr(min_height_ratio,16),
           'max_hprime_vs_numerical_diff':m.nstr(max_derivative_error,10)})
Path(__file__).with_name('comprobaciones.json').write_text(json.dumps(out,ensure_ascii=False,indent=2),encoding='utf-8')
print(json.dumps(out,ensure_ascii=False,indent=2))
