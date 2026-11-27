"""Verificación exacta de la muestra beta-binomial (3, 0, 2, 0)."""
from pathlib import Path
import sys

import sympy as sp

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "principal"))
from verificar_beta_binomial import datos, irreducible_rabin, polinomios, s


def main():
    _, _, a, b, q = polinomios(*datos((3, 0, 2, 0)))
    quintic = 231*s**5 + 499*s**4 - 224*s**3 - 1396*s**2 - 1200*s - 300
    assert sp.expand(q - 4*(s+1)*(2*s**3 + 24*s**2 + 67*s + 30)*quintic) == 0
    factors = {
        13: [s**5 - 6*s**4 + s**3 + 6*s**2 - 3*s - 4],
        23: [s**2 - s - 11, s**3 - 6*s**2 + 11*s - 2],
    }
    for prime, parts in factors.items():
        reduced = sp.Poly(quintic, s, modulus=prime)
        assert reduced.degree() == 5 and sp.gcd(reduced, reduced.diff()).degree() == 0
        assert sp.Poly(sp.prod(parts), s, modulus=prime) == reduced.monic()
        for part in parts:
            irreducible_rabin(part, prime)

    alpha = (1155*s**4 - 3973*s**3 - 6160*s**2 + 10682*s + 11440) / 4430
    for numerator, expected in [(s*a, alpha), (s*(b-a), s-alpha)]:
        assert sp.rem(numerator - b*expected, quintic, s) == 0
        assert sp.degree(expected, s) == 4
    assert sp.gcd(b, quintic) == 1
    print("Grado 5, ciclos (5) y (2,3), y recuperación de ambos parámetros verificados.")


if __name__ == "__main__":
    main()
