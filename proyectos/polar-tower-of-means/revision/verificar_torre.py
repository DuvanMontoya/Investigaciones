"""Verifica la compresión de raíces y la eliminación con polinomios exactos."""
from itertools import combinations, combinations_with_replacement
from math import comb, prod

import sympy as sp


def elementary(roots, k):
    return sum(prod(group) for group in combinations(roots, k))


def check():
    t = sp.Symbol("t")
    vertex_x, vertex_y = sp.Rational(5, 2), -sp.Rational(9, 4)
    for base, intercept in [(0, sp.Rational(8, 5)), (2, -2)]:
        height = (base-1)*(base-4)
        slope = (height-vertex_y)/(base-vertex_x)
        assert vertex_y+slope*(intercept-vertex_x) == 0
    cases = 0
    for m in range(2, 7):
        # Columns of E form a basis of the hyperplane perpendicular to (1,...,1).
        basis = sp.eye(m)[:, :m-1] - sp.eye(m)[:, -1] * sp.ones(1, m-1)
        projection = sp.eye(m) - sp.ones(m, m)/m
        for roots in combinations_with_replacement((1, 2, 4), m):
            q = sp.Poly(prod(t-r for r in roots), t)
            compression = (projection * sp.diag(*roots) * basis)[:m-1, :]
            assert sp.expand(compression.charpoly(t).as_expr()-q.diff().as_expr()/m) == 0
            hm = -m*q.eval(0)/q.diff().eval(0)
            hm_derived = -(m-1)*q.diff().eval(0)/q.diff().diff().eval(0)
            assert hm_derived >= hm
            assert bool(hm_derived == hm) == (min(roots) == max(roots))
            for k in range(1,m):
                subtotal = sum(elementary(roots[:i]+roots[i+1:],k) for i in range(m))
                assert subtotal*comb(m,k) == m*comb(m-1,k)*elementary(roots,k)
            cases += 1
        polynomial = t**m-1
        assert sp.cancel(t-m*polynomial/polynomial.diff(t) - t**(1-m)) == 0
    print(f"{cases} listas de raíces: compresión, monotonía armónica y eliminación verificadas.")


if __name__ == "__main__":
    check()
