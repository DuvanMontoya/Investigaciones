"""Exact certificates for uniqueness/existence of the m=3 beta-binomial MLE.
Requires SymPy. No numerical tolerance is used in the proof certificates.
"""
import json
from pathlib import Path
import sympy as S

x,y,z,w,p,r,d=S.symbols('x y z w p r d')
s=x+y
q=[y*(y+1)*(y+2),3*x*y*(y+1),3*x*(x+1)*y,x*(x+1)*(x+2)]
q=[t/(s*(s+1)*(s+2)) for t in q]
sa=[S.factor(S.diff(t,x)/t) for t in q]
sb=[S.factor(S.diff(t,y)/t) for t in q]
H=[S.Matrix([[S.diff(sa[i],x),S.diff(sa[i],y)],[S.diff(sb[i],x),S.diff(sb[i],y)]]) for i in range(4)]
C=3*x**3+3*x**2-(3*y**2+5*y+2)*x-4*y**2-6*y-2
assert S.expand(C.subs(x,y+S.Rational(1,2))) == -3*y**2-S.Rational(21,4)*y-S.Rational(15,8)
assert S.expand(C.subs(x,y+1)) == 2*y+2
cert={}
D=[]
for missing in [0,1]:
 inds=[i for i in range(4) if i!=missing]
 A=S.Matrix([[1]*3,[sa[i] for i in inds],[sb[i] for i in inds]])
 n=[S.factor(t) for t in A.inv()*S.Matrix([1,0,0])]
 assert all(S.cancel(t)==0 for t in A*S.Matrix(n)-S.Matrix([1,0,0]))
 hh=S.zeros(2)
 for ni,i in zip(n,inds):hh+=ni*H[i]
 hh=hh.applyfunc(S.factor)
 hxx=hh[0,0];det=S.factor(hh[0,0]*hh[1,1]-hh[0,1]*hh[1,0])
 num,den=S.fraction(hxx)
 assert all(a>0 for a in S.Poly(-num,x,y).coeffs())
 assert all(a>0 for a in S.Poly(S.expand(den),x,y).coeffs())
 num,den=S.fraction(det)
 assert all(a>0 for a in S.Poly(S.expand(den),x,y).coeffs())
 D.append(num)
 if missing==0:
  ni=n[inds.index(2)]
  assert S.factor(ni/C)==y/(x*s*(s+1)*(s+2))
 else:
  ni=n[inds.index(3)]
  assert S.cancel(ni/(-C.xreplace({x:y,y:x}))-x*(x+2)/(s*(s+1)*(s+2)*(3*x*y+4*x+2*y+2)))==0
 cert[f'endpoint_missing_{missing}']={'counts':[str(t) for t in n],'hxx':str(hxx),'determinant':str(det)}

def positive_coefficients(name,expr,variables):
 P=S.Poly(S.expand(S.cancel(expr)),*variables)
 assert all(c>0 for c in P.coeffs()), name
 cert[name]={'variables':[str(v) for v in variables], 'terms':len(P.terms()),'minimum_coefficient':str(min(P.coeffs())), 'polynomial':str(P.as_expr())}

positive_coefficients('D0_x_y_half_z',D[0].subs(x,y+S.Rational(1,2)+z),(y,z))
positive_coefficients('D1_x_y_z',D[1].subs(x,y+z),(y,z))
E=S.Poly(S.expand(D[1].subs(y,x+z)),x,z)
positive_coefficients('D1_y_x_unit_interval',(1+w)**E.degree(z)*E.as_expr().subs(z,1/(1+w)),(x,w))

qr=[(1-p)*(1-p+p*r)*(1-p+(1+p)*r)/(1+r),3*p*(1-p)*(1-r)*(1-p+p*r)/(1+r),3*p*(1-p)*(1-r)*(p+(1-p)*r)/(1+r),p*(p+(1-p)*r)*(p+(2-p)*r)/(1+r)]
# For Delta=0, normalized frequencies in terms of mean p and last probability d.
n=[1-3*p+3*p*p-d,3*p-6*p*p+3*d,3*p*p-3*d,d]
cross=S.factor(sum(n[i]*S.diff(S.log(qr[i]),p,r).subs(r,0) for i in range(4)))
assert cross==0
r2=[S.factor(S.diff(S.log(t),r,2).subs(r,0)) for t in qr]
expected=[-p*(p+4)/(1-p)**2,-p*p/(1-p)**2,-(1-p)**2/p**2,-(1-p)*(5-p)/p**2]
assert all(S.factor(a-b)==0 for a,b in zip(r2,expected))
cert['boundary_Delta0']={'cross':str(cross),'individual_second_derivatives':[str(t) for t in r2]}

# Exact saturated subfamily and symmetric formula verification.
mu,v=S.symbols('mu v')
a=mu*(mu-v)/(v-mu**2);b=(1-mu)*(mu-v)/(v-mu**2)
third=v*(2*v-mu*v-mu**2)/(mu+v-2*mu**2)
assert S.factor(q[3].subs({x:a,y:b})-third)==0
A,B=S.symbols('A B',positive=True)
a=2*B/(3*A-B)
qs=[S.factor(t.subs({x:a,y:a})) for t in q]
assert all(S.cancel(u-v)==0 for u,v in zip(qs,[A/(2*(A+B)),B/(2*(A+B)),B/(2*(A+B)),A/(2*(A+B))]))
cert['symmetric_verified']=True
path=Path(__file__).with_name('estadistica_certificates.json')
path.write_text(json.dumps(cert,indent=2))
print('All exact theorem certificates PASSED.')
for k,vv in cert.items():
 if isinstance(vv,dict) and 'terms' in vv:print(k,vv['terms'],vv['minimum_coefficient'])
print('Certificate:',path)
