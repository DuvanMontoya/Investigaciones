"""Recalcula la expresión histórica y contrasta los factores de criba por enumeración."""
import csv
import math
from collections import Counter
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


def check_signs():
    for r, expected in ((1, (9,2,8)), (2, (45,3,20)), (5, (305,8,56)),
                        (10, (1245,20,176)), (25, (7825,80,736))):
        radius = 2*r
        values = [radius*radius - x*x - y*y for x in range(-radius,radius+1)
                  for y in range(-radius,radius+1) if x*x+y*y < radius*radius]
        primes = [v for v in values if sp.isprime(v)]
        assert (len(values), len(set(primes)), len(primes)) == expected
        by_norm = {}
        for n in range(radius*radius):
            # El carácter cuadrático módulo cuatro se anula en los divisores pares.
            count = 1 if n == 0 else 4*sum((1 if d%4 == 1 else -1)
                                           for d in sp.divisors(n) if d%2)
            if count:
                by_norm[radius*radius - n] = count
        assert dict(Counter(values)) == by_norm

    for h, r, step in ((20, 5, 3), (32, 18, 5), (30, 25, 7)):
        radius = 2*r
        if radius <= h:
            area = math.pi*radius**2
        elif radius >= math.sqrt(2)*h:
            area = 4*h*h
        else:
            segment = radius**2*math.acos(h/radius) - h*math.sqrt(radius**2-h*h)
            area = math.pi*radius**2 - 4*segment
        counts = [[0]*step for _ in range(step)]
        for x in range(-h,h+1):
            for y in range(-h,h+1):
                if x*x + y*y < radius*radius:
                    counts[x%step][y%step] += 1
        assert all(abs(n - area/step**2) <= 8*h/step+2 for row in counts for n in row)


def check_quadratic_weights():
    for field, r, z in ((3,1,9), (4,5,15), (7,7,24), (20,3,18)):
        support = [d for d in range(1,z+1) if sp.mobius(d)]
        def rate(d):
            return math.prod((Fraction(local_count(field,r,p),p*p) for p in sp.factorint(d)),
                             start=Fraction(1))
        rates = {d: rate(d) for d in support}
        g = {d: math.prod((rates[p]/(1-rates[p]) for p in sp.factorint(d)), start=Fraction(1))
             for d in support}
        total = sum(g.values())
        y = {d: int(sp.mobius(d))*g[d]/total for d in support}
        weights = {d: sum(int(sp.mobius(t//d))*y[t] for t in support if t%d == 0)/rates[d]
                   for d in support}
        assert weights[1] == 1 and all(abs(weights[d]) <= d*d for d in support)
        assert all(sum(weights[t]*rates[t] for t in support if t%d == 0) == y[d]
                   for d in support)
        main = sum(weights[d]*weights[e]*rate(math.lcm(d,e)) for d in support for e in support)
        assert main == 1/total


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
    check_signs()
    check_quadratic_weights()
    boxes = check_boxes_and_moments()
    print(f"Once constantes, 462 conteos locales, {boxes} cajas y momentos periódicos comprobados.")


if __name__ == "__main__":
    check()
