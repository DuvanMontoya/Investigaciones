"""Recalcula la expresión histórica y contrasta los factores de criba por enumeración."""
import csv
import math
from pathlib import Path

import mpmath as mp
import sympy as sp


CASES = (3, 4, 7, 11, 19, 43, 67, 163, 8, 15, 20)


def reduced_class_number(d):
    count = 0
    for a in range(1, math.isqrt(d//3)+1):
        for b in range(-a, a+1):
            c, rem = divmod(b*b+d,4*a)
            if rem or a > c or math.gcd(a,b,c) > 1:
                continue
            if (abs(b) == a or a == c) and b < 0:
                continue
            count += 1
    return count


def evaluated_rows():
    mp.mp.dps = 80
    for d in CASES:
        h = reduced_class_number(d)
        w = {3: 6, 4: 4}.get(d,2)
        # Group the Dirichlet series by residue class. Character sum zero cancels the common divergence.
        chi = [int(sp.kronecker_symbol(-d, a)) for a in range(1,d+1)]
        assert sum(chi) == 0
        l1 = -mp.fsum(c*mp.digamma(mp.mpf(a)/d) for a,c in enumerate(chi,1) if c)/d
        assert abs(l1 - 2*mp.pi*h/(w*mp.sqrt(d))) < mp.mpf("1e-74")
        ram = mp.fprod(mp.mpf(int(p))/(int(p)-1) for p in sp.factorint(d))
        value = 2*mp.pi*mp.exp(-mp.euler)*mp.sqrt(l1/mp.zeta(2))*ram/(w*mp.sqrt(d))
        yield (d,h,w,mp.nstr(l1,26),mp.nstr(value,26))


def local_count(d, r, p):
    split = int(sp.kronecker_symbol(-d, p))
    if split == 0:
        return p if (2*r) % p == 0 else 2*p
    if (2*r) % p == 0:
        return 2*p-1 if split == 1 else 1
    return p-split


def check():
    rows = list(evaluated_rows())
    with Path(__file__).with_name("constantes.csv").open(encoding="utf8",newline="") as handle:
        expected = list(csv.reader(handle))[1:]
    assert expected == [list(map(str,row)) for row in rows]
    for d in CASES:
        # Integral basis 1, (b+sqrt(-d))/2 for b = d mod 2.
        b = d % 2
        c = (b*b+d)//4
        for r in (1,5,6):
            for p in sp.primerange(2,44):
                count = sum((x*x+b*x*y+c*y*y-4*r*r) % p == 0
                            for x in range(p) for y in range(p))
                assert count == local_count(d,r,p)
    print("Once constantes y 462 conteos locales comprobados.")


if __name__ == "__main__":
    check()
