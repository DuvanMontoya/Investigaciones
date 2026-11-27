"""Comprueba la reducción racional sobre Q con polos racionales y la comparación de frecuencias."""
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
    simple = sp.S.Zero
    for factor, multiplicity in denominator.factor_list()[1]:
        if factor.degree() != 1:
            raise ValueError("This implementation requires rational pole locations")
        pole = -factor.nth(0) / factor.nth(1)
        for order in range(multiplicity, 1, -1):
            leading = sp.cancel(current * (x - pole)**order).subs(x, pole)
            term = -leading / ((order - 1) * (x - pole)**(order - 1))
            primitive_weight += term
            current = sp.cancel(current - term.diff(x) - derivative * term)
        residue = sp.cancel(current * (x - pole)).subs(x, pole)
        simple += residue / (x - pole)
    polynomial = sp.cancel(current - simple)
    quotient, remainder = reduce_polynomial(exponent, polynomial, x)
    return sp.cancel(primitive_weight + quotient), sp.cancel(simple + remainder)


def check():
    cases = [(x, 1/x**2, -1/x, 1/x), (x**2, 1/x**2, -1/x, 2)]
    for p in (3*x, x**2+x, x**4-2*x+2):
        for order in range(1, 5):
            q = x**3 + 3/(x-2)**order - 1/(2*x+1)
            remainder = 2/(x-2) - 3/(2*x+1)
            if sp.degree(p, x) > 1:
                remainder += x**(sp.degree(p, x)-2)
            cases.append((p, q.diff(x) + p.diff(x)*q + remainder, q, remainder))
    for p, weight, expected_q, expected_r in cases:
        q, remainder = reduce_rational(p, weight)
        assert sp.cancel(q - expected_q) == 0
        assert sp.cancel(remainder - expected_r) == 0
        assert sp.cancel(weight - q.diff(x) - p.diff(x)*q - remainder) == 0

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
