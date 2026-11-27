import sympy as s

x,a,y=s.symbols("x a y")
for n in range(2,11):
    expected=(-1)**(n*(n-1)//2)*n**n*(-a)**(n-1)
    assert s.expand(s.discriminant(x**n-a,x)-expected)==0
for f,disc,pair,order in ((x**4-4*x**2+2,2048,s.sqrt(2),4),(x**4-2,-2048,s.sqrt(-2),8)):
    assert s.discriminant(f,x)==disc
    assert s.polys.numberfields.galois_group(f,x)[0].order()==order
    factors=s.factor_list(f,extension=pair)[1]
    assert sorted(s.degree(v,x) for v,_ in factors)==([2,2] if order==4 else [4])
f=s.Poly(x**5-x-1,x,modulus=3)
assert (s.Poly(x**9-x,x,modulus=3)%f).as_expr()==x**4+1
assert f.is_irreducible and s.discriminant(x**5-x-1,x)==2869
print("Nueve discriminantes simbólicos, dos resoluciones cuárticas y la quíntica comprobados.")
