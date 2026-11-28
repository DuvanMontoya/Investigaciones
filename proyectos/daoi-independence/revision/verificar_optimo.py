"""Contraste de las tres ramas y de la ramificación del candidato algebraico."""
from math import sqrt
import sympy as sp


def value(a, b, p, x, y):
    alpha = (a-x*x)/((1-y)**2-x*x)
    beta = (b-y**p)/((1-x)**p-y**p)
    return alpha+beta-alpha*beta


def candidates(a, b, p):
    xmax, ymax = sqrt(a), b**(1/p)
    pairs = [(0, ymax), (xmax, 0)]
    peak = 1/(2+p)
    def level(x):
        return 2*x*(1-x)**p/(p+(p+2)*x)
    if b < level(peak):
        low, high = 0, peak
        for _ in range(64):
            mid = (low+high)/2
            if level(mid) < b:
                low = mid
            else:
                high = mid
        if high <= xmax:
            pairs.append((high, 0))
    return pairs


def check_rectangle():
    winners = set()
    cases = 0
    for p in (1, 0.5, 2/3, sqrt(0.5), 0.2):
        for xmax in (0.02, 0.1, 0.2, 0.4, 0.6, 0.8):
            for ymax in (0.001, 0.01, 0.06, 0.16, 0.35, 0.6):
                if xmax+ymax >= 1:
                    continue
                a, b = xmax**2, ymax**p
                pairs = candidates(a,b,p)
                values = [value(a,b,p,x,y) for x,y in pairs]
                best = max(values)
                if values.count(best) == 1:
                    winners.add(values.index(best))
                for i in range(33):
                    for j in range(33):
                        assert value(a,b,p,xmax*i/32,ymax*j/32) <= best+1e-12
                if p == 1 and len(pairs) == 3:
                    radical = 2*b/(2-3*b+sqrt((2-3*b)**2-8*b))
                    assert abs(radical-pairs[2][0]) < 1e-12
                cases += 1
    for a in (0.30, 1/3, 0.40):
        b = 0.0001
        vals = [value(a,b,1,x,y) for x,y in candidates(a,b,1)]
        assert vals.index(max(vals)) == (2 if a < 1/3 else 0)
    assert winners == {0,1,2}
    return cases


def check_ramification():
    u = sp.symbols("u")
    for a,b in ((1,1),(1,2),(1,3),(2,3),(3,5)):
        p = sp.Rational(a,b)
        x = 1-u**b
        numerator = 2*b*x*u**a
        denominator = 2*(a+b)-(a+2*b)*u**b
        assert sp.degree(sp.gcd(numerator, denominator), u) == 0
        assert sp.degree(numerator,u) == a+b
        derivative = sp.diff(numerator,u)*denominator - numerator*sp.diff(denominator,u)
        divisor = u**(a-1)*(u**b-2)*(u**b-(p+1)/(p+2))
        quotient = sp.cancel(derivative/divisor)
        assert quotient != 0 and u not in quotient.free_symbols
        level = numerator/denominator
        stationary = (level/u**a-x*x)/(1-x*x)
        recovered = x*(2-(p+2)*x)/((1-x)*(p+(p+2)*x))
        assert sp.cancel(stationary-recovered)==0
        assert sp.limit(recovered,u,1)==0 and sp.limit(1/recovered,u,0)==0


if __name__ == "__main__":
    print("Rectángulos contrastados:", check_rectangle())
    check_ramification()
    print("Cinco cubiertas racionales y las tres ramas extremales verificadas.")
