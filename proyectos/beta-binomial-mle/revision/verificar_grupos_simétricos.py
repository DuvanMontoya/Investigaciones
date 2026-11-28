"""Certificados de Frobenius sobre todos los puntos críticos para m=4,5,6."""
import sympy as sp

x, s = sp.symbols("x s")
CASES = (
    (4, 229, (2, 5, 15), (1, 1, 6, 14)),
    (5, 43, (1, 1, 2, 13, 23), (1, 2, 6, 31)),
    (6, 457, (1, 1, 2, 59), (1, 1, 1, 1, 2, 15, 42)),
)


def verify_fiber(weights, prime, degrees):
    m = len(weights) - 1
    total = sum(weights)
    poles = sp.prod(x + j for j in range(m))
    poles_s = poles.subs(x, s)
    partials = [sp.div(poles, x + j, x)[0] for j in range(m)]
    left = sum(sum(weights[j + 1:]) * partials[j] for j in range(m))
    right = sum(sum(weights[:m - j]) * partials[j] for j in range(m))
    left = sp.expand(poles_s * left - total * poles_s.diff(s) * poles)
    right = sp.expand((poles_s * right - total * poles_s.diff(s) * poles).subs(x, s - x))
    field = sp.GF(prime)
    ring = field.poly_ring(s)
    f = sp.Poly(left, x, domain=ring)
    g = sp.Poly(right, x, domain=ring)
    subresultants = f.subresultants(g)
    assert [v.degree() for v in subresultants[-2:]] == [1, 0]

    def mod_poly(value):
        return sp.Poly(value, s, modulus=prime)

    residual = mod_poly(subresultants[-1].as_expr()).monic()
    boundary = mod_poly(poles_s * poles_s.diff(s))
    while (common := residual.gcd(boundary)).degree() > 0:
        residual = residual.exquo(common)
    factors = residual.factor_list()[1]
    assert all(power == 1 for _, power in factors)
    assert tuple(sorted(factor.degree() for factor, _ in factors)) == degrees
    assert residual.degree() == m * (5 * m - 9) // 2

    # Recover x in the entire product of residue fields from the linear subresultant.
    linear = subresultants[-2]
    slope, offset = (mod_poly(value) for value in linear.all_coeffs())
    alpha = (-offset * slope.invert(residual)).rem(residual)

    def at_alpha(polynomial):
        value = mod_poly(0)
        for coefficient in polynomial.all_coeffs():
            value = (value * alpha + mod_poly(coefficient)).rem(residual)
        return value

    assert at_alpha(f).is_zero and at_alpha(g).is_zero
    assert at_alpha(sp.Poly(poles * poles.subs(x, s - x), x, domain=ring)).gcd(residual).degree() == 0
    determinant = f.diff() * sp.Poly(right.diff(s), x, domain=ring)
    determinant -= g.diff() * sp.Poly(left.diff(s), x, domain=ring)
    assert at_alpha(determinant).gcd(residual).degree() == 0


if __name__ == "__main__":
    for m, prime, first, second in CASES:
        verify_fiber((2, 3, 1, 4, 5, 2, 6)[:m + 1], prime, first)
        verify_fiber((3, 1, 2, 5, 4, 3, 2)[:m + 1], prime, second)
        print(f"m={m}, p={prime}: {first} y {second}", flush=True)
