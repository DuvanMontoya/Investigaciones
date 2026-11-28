"""Recalcula la expresión histórica y contrasta los factores de criba por enumeración."""
import csv
import math
from fractions import Fraction
from itertools import combinations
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


def check_boxes_and_moments():
    boxes = 0
    for d in (3, 4, 7, 20):
        b = d % 2
        c = (b * b + d) // 4
        for r in (1, 5, 6):
            for h, z in ((12, 5), (25, 7), (61, 11)):
                primes = list(sp.primerange(2, z + 1))
                length = 2 * h + 1
                modulus = math.prod(primes)
                survivors = 0
                pairs = 0
                singles = 0
                for x in range(-h, h + 1):
                    for y in range(-h, h + 1):
                        value = 4 * r * r - (x * x + b * x * y + c * y * y)
                        survivors += math.gcd(value, modulus) == 1
                        hits = sum(value % p == 0 for p in primes)
                        singles += hits
                        pairs += hits * (hits - 1) // 2
                box = Fraction(survivors, length ** 2)
                lower = 1 - Fraction(singles, length ** 2)
                upper = lower + Fraction(pairs, length ** 2)
                assert lower <= box <= upper
                rates = [Fraction(local_count(d, r, p), p * p) for p in primes]
                product = math.prod(1 - rate for rate in rates)
                gap = sum(left * right for left, right in combinations(rates, 2))
                local_lower = 1 - sum(rates)
                assert local_lower <= product <= local_lower + gap
                error = Fraction(3 * z ** 2, length) * math.prod(1 + rate for rate in rates)
                assert abs(box - product) <= gap + error
                boxes += 1

        primes = [3, 5, 7]
        modulus = math.prod(primes)
        ratios = {p: Fraction(p ** 2 - local_count(d, p, p),
                              p ** 2 - local_count(d, 1, p)) for p in primes}
        moments = []
        for order in (1, 2):
            direct = sum(math.prod(ratios[p] ** order for p in primes if r % p == 0)
                         for r in range(1, modulus + 1)) / Fraction(modulus)
            product = math.prod(1 + (ratios[p] ** order - 1) / p for p in primes)
            assert direct == product
            moments.append(direct)
        assert moments[1] > moments[0] ** 2
    return boxes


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
    boxes = check_boxes_and_moments()
    print(f"Once constantes, 462 conteos locales, {boxes} cajas y momentos periódicos comprobados.")


if __name__ == "__main__":
    check()
