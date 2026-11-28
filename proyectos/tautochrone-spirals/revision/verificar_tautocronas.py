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

# Arco no radial: radio y longitud estrictamente crecientes para t positivo.
x, y = t-t**3/3, t**2
X = s.expand(x**2 + y**2)
length = t+t**3/3
Y = length**2
assert s.expand(x**2-y*(1-y/3)**2) == 0
assert s.expand(s.diff(x,t)**2+s.diff(y,t)**2-s.diff(length,t)**2) == 0
assert s.expand(3*(2*X-Y)**2-(Y-X)*(3+Y-X)**2) == 0
assert s.limit((Y-X)/X**2,t,0) == s.Rational(1,3)
curvature = (s.diff(x,t)*s.diff(y,t,2) - s.diff(y,t)*s.diff(x,t,2))/s.diff(length,t)**3
assert curvature.subs(t,0) == 2
# La identidad logarítmica se coteja sin diferenciar una inversa implícita.
# r*z'/z = 2i*(x*y_t-y*x_t)/X_t para z=(x+iy)/sqrt(X).
lhs = -(2*(x*s.diff(y,t)-y*s.diff(x,t))/s.diff(X,t))**2
rhs = 1-X*s.diff(Y,t)**2/(Y*s.diff(X,t)**2)
assert s.cancel(lhs-rhs) == 0
print("Curva cúbica, potencial algebraico y ecuación logarítmica comprobados.")
