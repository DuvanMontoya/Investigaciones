import sympy as s

u,a,b,z = s.symbols("u a b z", real=True)
q = s.tanh(u)**2
eta = -s.log(s.cosh(u))+s.log(1+a*q+b*q**2)
expansion = eta.series(u,0,6).removeO().expand()
assert s.simplify(2*expansion.coeff(u,2)-(2*a-1))==0
fourth = 24*expansion.coeff(u,4)
assert s.simplify(fourth-(2-16*a+24*b-12*a**2))==0
assert s.simplify(fourth.subs(b,a*a)-(2-16*a+12*a*a))==0
assert s.simplify(fourth.subs(b,a)-(2+8*a-12*a*a))==0
assert s.diff(s.tanh(u)**4/5,u,4).subs(u,0) == s.Rational(24,5)
for weights in (((0,1),(1,2)),((s.Rational(1,3),2),(s.Rational(3,4),3))):
    mass=sum(w for y,w in weights)
    def moment(j):
        return sum(s.sympify(y)**j*w for y,w in weights)/mass
    for j in range(8):
        for k in range(8):
            test=sum((-1)**i*s.binomial(k,i)*moment(j+i) for i in range(k+1))
            direct=sum(s.sympify(y)**j*(1-y)**k*w for y,w in weights)/mass
            assert test==direct and test>=0
print("Expansión a cuarto orden, dos extremos y 128 diferencias de Hausdorff verificadas.")
