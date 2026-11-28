"""Verifica la clasificación simétrica y la inferencia en la frontera binomial."""
from collections import defaultdict
from fractions import Fraction
from math import comb
from pathlib import Path
import sys
from itertools import product

import sympy as sp


def check_quartics():
    s = sp.Symbol("s", positive=True)
    a, b, c = counts = sp.symbols("a b c")
    for m, high_poles in ((4, (4, 6)), (5, (6, 8))):
        full_counts = (a, b, c, b, a) if m == 4 else (a, b, c, c, b, a)
        masses = [sp.factor(comb(m, x) * sp.rf(s/2, x) * sp.rf(s/2, m-x) / sp.rf(s, m))
                  for x in range(m+1)]
        score = sum(n * sp.diff(q, s)/q for n, q in zip(full_counts, masses))
        den = sp.prod(s+i for i in (0, 1, 2, 3, *high_poles))
        poly = sp.Poly(sp.cancel(score * den), s)
        coefficients = poly.all_coeffs()
        expected = {
            4: [(-12, 0, 2), (-108, 12, 26), (-300, 120, 114),
                (-264, 336, 204), (0, 288, 144)],
            5: [(-20, -4, 4), (-220, -28, 68), (-660, 92, 372),
                (-600, 552, 744), (0, 576, 576)]
        }[m]
        assert coefficients == [sum(n*v for n, v in zip(counts, row)) for row in expected]
        normalized = [sp.expand(v/(-v.coeff(a))) for v in coefficients[:-1]]
        for lhs, rhs in zip(normalized, normalized[1:]):
            difference = sp.expand(rhs - lhs)
            assert difference.coeff(a) == 0
            assert difference.coeff(b) > 0 and difference.coeff(c) > 0

        example = sp.Poly(-poly.as_expr().subs({a: 1, b: 1, c: 2}), s).primitive()[1]
        primes = (7, 5) if m == 4 else (11, 7)
        for prime, degrees in zip(primes, ([4], [1, 3])):
            reduced = sp.Poly(example.as_expr(), s, modulus=prime)
            assert reduced.degree() == 4 and reduced.gcd(reduced.diff()).degree() == 0
            factors = sp.factor_list(reduced)[1]
            assert sorted(f.degree() for f, power in factors for _ in range(power)) == degrees
        assert example.count_roots(0, sp.oo) == 1


def check_rational_fibres():
    x, y, lam = sp.symbols("x y lambda", positive=True)
    masses = sp.Matrix([comb(3, i)*sp.rf(x,i)*sp.rf(y,3-i)/sp.rf(x+y,3) for i in range(4)])
    u, v, w = [(x+i)*(y+2-i) for i in range(3)]
    direction = sp.Matrix([-u, u+2*v, -2*v-w, w])
    assert sum(direction) == 0
    for param in (x, y):
        score = sp.Matrix([sp.diff(q, param)/q for q in masses])
        assert sp.cancel(score.dot(masses)) == 0
        assert sp.cancel(score.dot(direction)) == 0
    sample = (34, 35, 9, 12)
    f = (masses+lam*direction).subs({x: 1, y: 2, lam: sp.Rational(1,180)})
    assert list(90*f) == list(sample)
    assert f != masses.subs({x: 1, y: 2})

    sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "principal"))
    from verificar_beta_binomial import datos, polinomios, s
    *_, q = polinomios(*datos(sample))
    assert q.subs(s, 3) == 0
    base = (3, 1, 2, 5)
    *_, original = polinomios(*datos(base))
    for multiple in (1, 5):
        shifted = tuple(v + multiple*31*61*67*n for n, v in zip(sample, base))
        *_, lifted = polinomios(*datos(shifted))
        for prime in (31, 61, 67):
            assert sp.Poly(original, s, modulus=prime) == sp.Poly(lifted, s, modulus=prime)


def conditional_weights(n):
    # Coeficientes en el número de éxitos t y de pares de éxitos k.
    weights = {(0, 0): 1}
    for _ in range(n):
        next_weights = defaultdict(int)
        for (total, pairs), weight in weights.items():
            for x in range(4):
                next_weights[total+x, pairs+comb(x, 2)] += comb(3, x)*weight
        weights = next_weights
    return weights


def check_conditional():
    for n in range(1, 5):
        direct = defaultdict(int)
        for bits in product((0, 1), repeat=3*n):
            k = sum(comb(sum(bits[i:i+3]), 2) for i in range(0, 3*n, 3))
            direct[sum(bits), k] += 1
        assert direct == conditional_weights(n)
    for obs, expected in [((3, 1, 2, 5), Fraction(5, 3596)), ((3, 0, 2, 0), Fraction(10, 91))]:
        n = sum(obs)
        t = sum(i*f for i, f in enumerate(obs))
        k = obs[2] + 3*obs[3]
        weights = conditional_weights(n)
        assert all(sum(v for (u, _), v in weights.items() if u == j) == comb(3*n, j)
                   for j in range(3*n+1))
        tail = sum(v for (u, j), v in weights.items() if u == t and j >= k)
        assert Fraction(tail, comb(3*n, t)) == expected

    p = sp.Symbol("p", positive=True)
    q = 1-p
    h = [comb(x, 2)*q**2 + comb(3-x, 2)*p**2 - x*(3-x)*p*q for x in range(4)]
    mass = [comb(3, x)*p**x*q**(3-x) for x in range(4)]
    assert sp.simplify(sum(v*w for v, w in zip(h, mass))) == 0
    assert sp.simplify(sum(v**2*w for v, w in zip(h, mass)) - 3*(p*q)**2) == 0
    assert sp.simplify(sum((x-3*p)*v*w for x, (v,w) in enumerate(zip(h, mass)))) == 0


if __name__ == "__main__":
    check_quartics()
    check_conditional()
    check_rational_fibres()
    print("Dos cuárticas simétricas, certificados S4 colas condicionales y fibras de estimadores racionales comprobados.")
