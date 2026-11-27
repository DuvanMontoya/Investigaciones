"""Pruebas exactas del estimador pareado y de la sensibilidad al tiempo de encuentro."""
from fractions import Fraction
from itertools import product

import sympy as sp


def check_energy():
    for n in range(2, 9):
        total_u = total_v = 0
        for sample in product((-1, 1), repeat=n):
            off = diag = 0
            for i, x in enumerate(sample):
                for j, z in enumerate(sample):
                    k = 2*abs(x+z) - 2*abs(x-z)
                    if i == j:
                        diag += k
                    else:
                        off += k
            total_u += Fraction(off, n*(n-1))
            total_v += Fraction(off+diag, n*n)
        assert total_u == 0
        assert total_v/2**n == Fraction(4, n)


def check_event():
    r, t = sp.symbols("r t", positive=True)
    phase = t/r**sp.Rational(3, 2)
    state = sp.Matrix([r*sp.cos(phase), r*sp.sin(phase)])
    t_event = sp.pi*r**sp.Rational(3, 2)
    at_event = {t: sp.pi, r: 1}
    partial = state.diff(r).subs(at_event)
    velocity = state.diff(t).subs(at_event)
    dt = -partial[1]/velocity[1]
    assert dt == t_event.diff(r).subs(r, 1) == 3*sp.pi/2
    assert partial + velocity*dt == state.subs(t, t_event).diff(r).subs(r, 1)
    assert partial + velocity*dt == sp.Matrix([-1, 0])


if __name__ == "__main__":
    check_energy()
    check_event()
    print("508 muestras binarias y derivada orbital móvil comprobadas.")
