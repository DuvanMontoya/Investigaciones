"""Comprueba la reducción racional sobre Q sin extraer las raíces del denominador y la comparación de frecuencias."""
from pathlib import Path
import runpy

import sympy as sp


archived = Path(__file__).resolve().parents[1] / "principal" / "anc" / "verify.py"
reduce_polynomial = runpy.run_path(str(archived))["reduce_exp_polynomial"]
x = sp.Symbol("x")


def reduce_rational(exponent, weight):
    """Remove pole orders >= 2, then the polynomial image of D + P'."""
    current = sp.cancel(weight)
    denominator = sp.Poly(sp.denom(current), x, domain=sp.QQ)
    derivative = sp.diff(exponent, x)
    primitive_weight = sp.S.Zero
    if denominator.degree() > 0:
        radical = denominator.sqf_part().monic()
        square_free = radical.as_expr()
        inverse = radical.diff().invert(radical)
        highest_order = max(order for _, order in denominator.sqf_list()[1])
        for order in range(highest_order, 1, -1):
            scaled = sp.cancel(current * square_free**order)
            leading = sp.Poly(scaled, x, domain=sp.QQ).rem(radical)
            numerator = -(leading * inverse).rem(radical).as_expr() / (order - 1)
            term = numerator / square_free**(order - 1)
            primitive_weight += term
            current = sp.cancel(current - term.diff(x) - derivative * term)
    num, den = sp.fraction(current)
    polynomial, proper = sp.div(num, den, x, domain=sp.QQ)
    simple = proper / den
    quotient, remainder = reduce_polynomial(exponent, polynomial, x)
    return sp.cancel(primitive_weight + quotient), sp.cancel(simple + remainder)


def frequency_certificates(terms):
    """Reduce nonzero frequencies over QQ, with exponents normalized at x=0."""
    grouped = {}
    for exponent, weight in terms:
        exponent = sp.Poly(exponent, x, domain=sp.QQ).as_expr()
        if exponent.subs(x, 0) != 0:
            raise ValueError("Absorb constant shifts into the weights before reduction")
        grouped[exponent] = grouped.get(exponent, 0) + weight
    return {p: reduce_rational(p, w) for p, w in grouped.items() if p != 0}


def check():
    cases = [(x, 1/x**2, -1/x, 1/x), (x**2, 1/x**2, -1/x, 2)]
    for p in (3*x, x**2+x, x**4-2*x+2):
        for order in range(1, 5):
            q = x**3 + 3/(x-2)**order - 1/(2*x+1)
            remainder = 2/(x-2) - 3/(2*x+1)
            if sp.degree(p, x) > 1:
                remainder += x**(sp.degree(p, x)-2)
            cases.append((p, q.diff(x) + p.diff(x)*q + remainder, q, remainder))
    for p in (2*x, x**3-x):
        for factor in (x**2+1, x**3-2, (x**2+1)*(x-3)):
            for order in (1, 3):
                q = (x+2)/factor**order + 1/(x-1)
                remainder = (x-1)/factor
                if sp.degree(p, x) > 1:
                    remainder += x
                cases.append((p, q.diff(x) + p.diff(x)*q + remainder, q, remainder))
    cases.append((x, 0, 0, 0))
    for p, weight, expected_q, expected_r in cases:
        q, remainder = reduce_rational(p, weight)
        assert sp.cancel(q - expected_q) == 0
        assert sp.cancel(remainder - expected_r) == 0
        assert sp.cancel(weight - q.diff(x) - p.diff(x)*q - remainder) == 0

    # Distinct frequencies with integer relations and two terms at one frequency.
    terms = [(x**2, 1), (2*x**2, 4*x), (-x**2, -2*x), (x**2, -1), (0, 1/x)]
    assert frequency_certificates(terms) == {x**2: (0, 0), 2*x**2: (1, 0), -x**2: (1, 0)}
    assert frequency_certificates([(x**2, 1), (2*x**2, -1)]) == {
        x**2: (0, 1), 2*x**2: (0, -1)}
    # After taking the coefficient of exp(x²), D acts on u = exp(2ix).
    u = sp.Symbol("u")
    h, k = (sp.Function(name)(x) for name in ("h", "k"))
    laurent = h*u + k/u
    coefficient = sp.expand(laurent.diff(x) + 2*sp.I*u*laurent.diff(u)
                            + 2*x*laurent - (u+1/u)/2).coeff(u, 1)
    assert sp.simplify(coefficient - (h.diff(x)+(2*x+2*sp.I)*h-sp.Rational(1, 2))) == 0
    print(f"{len(cases)} rational normal forms and the Gaussian-cosine coefficient verified.")


if __name__ == "__main__":
    check()
