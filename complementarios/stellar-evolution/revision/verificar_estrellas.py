import math
import sympy as s


r,R,rho,G,M=s.symbols("r R rho G M",positive=True)
m=4*s.pi*rho*r**3/3
pressure=s.integrate(G*m*rho/r**2,(r,r,R))
potential=-s.integrate(G*m*4*s.pi*rho*r,(r,0,R))
assert s.simplify(potential+3*s.integrate(pressure*4*s.pi*r*r,(r,0,R)))==0
assert s.simplify(pressure.subs(r,0).subs(rho,3*M/(4*s.pi*R**3))-3*G*M**2/(8*s.pi*R**4))==0
mu=1.3271244e20
light=299792458
ledd=4*math.pi*light*mu/0.034
assert round(ledd/1e31,2)==1.47 and round(ledd/3.828e30,2)==3.84
assert round(100*(4500/5772)**4)==37
assert round(5**3.5)==280
assert round(2*10*mu/light**2/1000,1)==29.5
assert round(math.sqrt(3*math.pi/(32*6.67430e-11*1e-17))/(365.25*86400)/1e5,1)==6.7
assert round(3*1.4*1.9885e30/(4*math.pi*12000**3)/1e17,1)==3.8
print("Teorema virial, presión central y escalas numéricas del taller comprobados.")
