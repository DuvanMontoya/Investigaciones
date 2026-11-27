"""Contrasta la tabla DAOI y el coeficiente asintótico de la brecha."""
import mpmath as mp
import sympy as sp


def check_table():
    mp.mp.dps = 70
    a = b = mp.mpf("0.01")
    for p, expected in [(mp.mpf("0.5"), ("1.990627385508", "1.990627411663")),
                        (mp.mpf(1), ("1.992525708134", "1.992526310589"))]:
        x0 = 3*p*b/(4-9*b)
        c0 = p*(p+1)/(2*(1-x0)**(p+2))
        gamma = 1-b*(1+c0+p*x0)
        x = mp.findroot(lambda t: 2*t*(1-t)**p-b*(p+(2+p)*t), p*b/2)
        exact = a+(1-a)*(b/(1-x)**p-x*x)/(1-x*x)
        bound = a+(1-a)*(b+p*p*b*b/(4*gamma))
        assert exact >= b/(1-mp.sqrt(a))**p and bound >= exact
        for actual, published in zip((100*exact, 100*bound), expected):
            assert abs(actual-mp.mpf(published)) < mp.mpf("0.0000000000005")
        if p == 1:
            radical = 2*b/(2-3*b+mp.sqrt((2-b)*(2-9*b)))
            assert abs(radical-x) < mp.mpf("1e-65")


def check_asymptotic():
    b, p = sp.symbols("b p")
    x = p*b/2 + p*(p**2+p+2)*b**2/4 + p*(3*p**4+7*p**3+14*p**2+8*p+8)*b**3/16

    def series(expr, degree):
        return sp.series(expr, b, 0, degree+1).removeO().expand()

    score = 2*x*sum(sp.binomial(p,j)*(-x)**j for j in range(3))-b*(p+(p+2)*x)
    assert sp.simplify(series(score, 3)) == 0
    inverse = sum(sp.rf(p,j)*x**j/sp.factorial(j) for j in range(4))
    phi = series((b*inverse-x*x)*(1+x*x), 4)
    # (1+x²) suffices here: the numerator is O(b) and x is O(b).
    c = p*(p+1)/2
    gamma_inverse = 1+(1+c)*b+((1+c)**2+3*p*(c*(p+2)+p)/4)*b*b
    upper = b+p*p*b*b*gamma_inverse/4
    coefficient = p**4*(7*p**2+21*p+26)/96
    assert sp.simplify(sp.expand(upper-phi-coefficient*b**4)) == 0


if __name__ == "__main__":
    check_table()
    check_asymptotic()
    print("Tabla, solución por radicales para p=1 y brecha de cuarto orden verificadas.")
