import sympy as sp

# Rangos del sistema de scores en el abierto y en las dos clases de curvas añadidas.
a,b,i,j,m,v,t,p = sp.symbols("a b i j m v t p")
def covector(k):
    return [1/(a+k), -1/(b+m-1-k)]
det = sp.factor(sp.Matrix([covector(i),covector(j)]).det())
denominator = (a+i)*(a+j)*(b+m-1-i)*(b+m-1-j)
assert sp.factor(det*denominator-(i-j)*(a+b+m-1)) == 0
ratio = (p+i*t)/(1-p+(m-1-i)*t)
assert sp.factor((sp.diff(ratio,p)/ratio).subs(t,0)-1/(p*(1-p))) == 0
assert sp.factor((sp.diff(ratio,t)/ratio).subs(t,0)-(i/p-(m-1-i)/(1-p))) == 0
exceptional = (j-i+t)/(i-j+v*t)
assert sp.factor((sp.diff(exceptional,t)/exceptional).subs(t,0)-(1+v)/(j-i)) == 0

x,s=sp.symbols("x s")
for m in range(2,8):
    weights = [2,3,1,4,5,2,6,7][:m+1]
    n = sum(weights)
    dx = sp.prod(x+j for j in range(m))
    ds = dx.subs(x,s)
    prime = sp.diff(ds,s)
    left = sum(sum(weights[j+1:])*sp.div(dx,x+j,x)[0] for j in range(m))
    right = sum(sum(weights[:m-j])*sp.div(dx,x+j,x)[0] for j in range(m))
    f = sp.Poly(left*ds-n*prime*dx,x).as_expr()
    g = sp.Poly((right*ds-n*prime*dx).subs(x,s-x),x).as_expr()
    r = sp.Poly(sp.resultant(f,g,x),s,domain=sp.QQ)
    boundary=sp.Poly(ds*prime,s,domain=sp.QQ)
    while (common:=r.gcd(boundary)).degree()>0:
        r=r.exquo(common)
    expected = m*(5*m-9)//2
    assert r.degree()==expected and r.sqf_part().degree()==expected
    print(f"m={m}: {expected} raíces simples del eliminante residual")
