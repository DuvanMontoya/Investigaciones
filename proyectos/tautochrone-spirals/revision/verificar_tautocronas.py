"""Comprueba identidades de arco, inversión y curvatura para ramas regulares."""
import sympy as s


r,k,a,b,t,u = s.symbols("r k a b t u", positive=True)
for q in range(1,11):
    potential = a*r**2 + b*r**(2+q)
    radial = s.diff(potential,r)**2/(4*a*potential)-1
    assert s.limit(radial/r**q,r,0) == (q+1)*b/a
    assert s.limit(r*s.diff(radial,r)/radial,r,0) == q

for n in range(1,7):
    h = s.sqrt(b)*r**n
    angle = (h*s.sqrt(2+h*h)/2+s.asinh(h/s.sqrt(2)))/n
    assert s.simplify(1+(r*s.diff(angle,r))**2-(1+b*r**(2*n))**2)==0

A = s.symbols("A",positive=True)
radius = A**2*s.sin(u)**2
angle = 2*s.cot(u)+2*u
assert s.trigsimp(s.diff(radius,u)**2+(radius*s.diff(angle,u))**2-(2*A**2*s.cos(u))**2)==0
assert s.integrate(1/s.sqrt(1-t**2),(t,0,1))==s.pi/2
print("Diez órdenes analíticos, seis primitivas y el tiempo de caída comprobados.")
