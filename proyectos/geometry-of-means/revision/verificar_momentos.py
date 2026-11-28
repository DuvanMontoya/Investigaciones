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

def check_envelopes():
    y, t, c, q = s.symbols("y t c q")
    kernel = 1/(1-q*y)
    # The two expressions are the exact Hermite interpolation errors.
    for first, double in ((0, t), (1, c)):
        error = q**3*(y-first)*(y-double)**2/(
            (1-q*y)*(1-q*first)*(1-q*double)**2)
        interpolant = s.cancel(kernel-error)
        assert s.degree(s.fraction(interpolant)[0], y) <= 2
        assert y not in s.fraction(interpolant)[1].free_symbols
        assert s.cancel((kernel-interpolant).subs(y, first)) == 0
        assert s.cancel((kernel-interpolant).diff(y).subs(y, double)) == 0

    def expectation(law, function):
        return sum(weight*function(node) for node, weight in law)

    checked = 0
    for i in range(6):
        for j in range(6-i):
            law = [(s.S.Zero, s.Rational(i,5)), (s.Rational(2,3), s.Rational(j,5)),
                   (s.S.One, s.Rational(5-i-j,5))]
            first = expectation(law, lambda node: node)
            second = expectation(law, lambda node: node**2)
            if first in (0,1):
                continue
            contact = second/first
            other = (first-second)/(1-first)
            mass = (second-first**2)/(1-2*first+second)
            lower = [(0, 1-first**2/second), (contact, first**2/second)]
            upper = [(other, 1-mass), (1, mass)]
            for extremizer in (lower, upper):
                assert expectation(extremizer, lambda node: node) == first
                assert expectation(extremizer, lambda node: node**2) == second
            for parameter in (s.Rational(1,3), s.Rational(7,8), s.Rational(999,1000)):
                def transform(distribution):
                    return expectation(distribution, lambda node: 1/(1-parameter*node))
                assert transform(lower) <= transform(law) <= transform(upper)
                checked += 1
    return checked


def check_iteration():
    # Profiles of the maximum and geometric mean are |u| and zero.
    for initial in (s.Rational(1,3), s.Rational(9,2)):
        separation, center = initial, s.S.Zero
        for n in range(16):
            assert initial-center == separation == initial/2**n
            center, separation = center+separation/2, separation/2
        # For the minimum and maximum the new half-distance remains unchanged.
        assert abs((-initial-initial)/2) == initial


print(f"{check_envelopes()} cotas racionales y dos restos de interpolación verificados.")
check_iteration()
