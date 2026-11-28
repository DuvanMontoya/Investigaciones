import math
import sympy as s


r,R,rho,G,M=s.symbols("r R rho G M",positive=True)
m=4*s.pi*rho*r**3/3
pressure=s.integrate(G*m*rho/r**2,(r,r,R))
potential=-s.integrate(G*m*4*s.pi*rho*r,(r,0,R))
assert s.simplify(potential+3*s.integrate(pressure*4*s.pi*r*r,(r,0,R)))==0
assert s.simplify(pressure.subs(r,0).subs(rho,3*M/(4*s.pi*R**3))-3*G*M**2/(8*s.pi*R**4))==0
surface_pressure = s.symbols("P_s", nonnegative=True)
volume = 4*s.pi*R**3/3
integral = s.integrate((surface_pressure + pressure)*4*s.pi*r**2, (r, 0, R))
assert s.simplify(potential + 3*integral - 3*surface_pressure*volume) == 0
mu=1.3271244e20
light=299792458
ledd=4*math.pi*light*mu/0.034
assert round(ledd/1e31,2)==1.47 and round(ledd/3.828e30,2)==3.84
assert round(100*(4500/5772)**4)==37
assert round(5**3.5)==280
assert round(2*10*mu/light**2/1000,1)==29.5
assert round(math.sqrt(3*math.pi/(32*6.67430e-11*1e-17))/(365.25*86400)/1e5,1)==6.7
assert round(3*1.4*1.9885e30/(4*math.pi*12000**3)/1e17,1)==3.8
# Ecuación adimensional de Tolman--Oppenheimer--Volkoff, con densidad uniforme.
x, u = s.symbols("x u", positive=True)
a = s.sqrt(1 - u*x**2)
b = s.sqrt(1 - u)
p = (a - b)/(3*b - a)
rhs = -u*x*(1+p)*(1+3*p)/(2*(1-u*x**2))
assert s.simplify(s.diff(p,x) - rhs) == 0
assert s.simplify(p.subs(x,1)) == 0
central = p.subs(x,0)
assert s.limit(central/u,u,0) == s.Rational(1,4)
assert s.limit(central,u,s.Rational(8,9),dir="-") == s.oo

# P1--P10, con las unidades SI y el parámetro solar nominal del texto.
grav = 6.67430e-11
solar_mass = mu / grav
solar_radius = 6.957e8
assert round(9*(8000/5772)**4, 1) == 33.2
assert (1/2)**2 == 0.25
assert round(2**3.5, 1) == 11.3 and round(2**(-2.5), 3) == 0.177
assert round(2*7*mu/light**2/1000, 1) == 20.7
assert round((3*.8*solar_mass/(4*math.pi*(.01*solar_radius)**3))/1e9, 1) == 1.1
assert round(1.1**4, 3) == 1.464 and math.isclose(4*.8**4, 1.6384)
assert math.sqrt(1/100) == .1
assert round(light*.1/500/1000) == 60
binary_mass = 4*math.pi**2*1e30/(grav*(10*86400)**2)
assert round(binary_mass/1e29, 1) == 7.9 and round(binary_mass/solar_mass, 2) == .40
print("Virial, solución interior relativista, escalas y diez respuestas del taller comprobados.")
