"""Geometric S9 certificate for n=(3,1,2,z), beta-binomial m=3.

Run with algebra_certificates.py in the same directory.
Only exact arithmetic is used. The group-theoretic and local-discriminant
arguments are stated in beta_binomial_m3_investigacion.tex and its PDF.
"""
from pathlib import Path
import json
import sympy as sp
from algebra_certificates import compact_polynomials, s, N, t, h, u

z=sp.symbols('z')
_,_,Q=compact_polynomials()
Qline=sp.expand(Q.subs({N:z+6,t:3*z+5,h:3,u:z+3}))
assert sp.Poly(Qline,s).degree()==9
assert sp.expand(sp.Poly(Qline,s).LC()-39*(3*z+5)*(30*z+11))==0
assert sp.expand(3*(z+6)*(3*z+2)-(3*z+5)**2)==30*z+11

p=109
point=43
P=sp.Poly(Qline.subs(z,point),s,modulus=p)
factored=42*(s+7)*(s+52)**2*(s**2+34*s+6)*(s**4+27*s**3+24*s**2-45*s-45)
assert sp.Poly(P.as_expr()-factored,s,modulus=p).is_zero
common=sp.gcd(P,P.diff()).monic()
assert common==sp.Poly(s+52,s,modulus=p)
r=57
assert int(P.LC())%p==42
assert int(P.eval(r))%p==0
assert int(P.diff().eval(r))%p==0
assert int(P.diff().diff().eval(r))%p==62
Qz_value=int(sp.diff(Qline,z).subs({s:r,z:point}))%p
assert Qz_value==47

# A second calculation: full discriminant over F_109[z].
# The discriminant is a universal integer polynomial in the coefficients,
# so this is the exact reduction of Disc_s(Qline) in Z[z].
Pz=sp.Poly(Qline,s,domain=sp.GF(p).poly_ring(z))
D=sp.Poly(Pz.discriminant(),z,modulus=p)
expected=[11,85,21,30,25,10,9,18,77,65,65,98,80,100,75,30,54,6,68,92,85,29,79,98,71,57,25,43,56,53,49,9,63,44,44,106,69,75,70,72,94,65,18,50,104,93,47,32,35]
assert D.degree()==48
assert [int(c)%p for c in D.all_coeffs()]==expected
assert int(D.eval(point))%p==0
assert int(D.diff().eval(point))%p==86

result={
  'family_counts':['3','1','2','z'],
  'Q_degree_s':9,
  'Q_leading_coefficient':'39*(3*z+5)*(30*z+11)',
  'Delta':'30*z+11',
  'prime':p,'z0':point,'double_root':r,
  'Q_at_z0_factorization_mod_p':str(factored),
  'gcd_Q_Qs_mod_p':str(common.as_expr()),
  'Qss_at_double_root_mod_p':62,'Qz_at_double_root_mod_p':47,
  'discriminant_degree_mod_p':48,
  'discriminant_coefficients_descending_mod_p':expected,
  'D_at_z0_mod_p':0,'D_derivative_at_z0_mod_p':86,
  'assertions_passed':True,
}
Path(__file__).with_name('certificados_monodromia.json').write_text(json.dumps(result,indent=2)+'\n')
print('PASS: exact double root, transverse z-derivative, and simple discriminant zero modulo109.')
print('D(43)=0, D_prime(43)=86 mod109; discriminant is not a square over C(z).')
print('With the stated arithmetic S9 specialization and geometric normality, geometric group is S9.')
