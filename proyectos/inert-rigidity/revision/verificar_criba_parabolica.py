"""Verifica las identidades de Selberg y los residuos de las dos cribas."""
from fractions import Fraction
from itertools import combinations
from math import gcd, isqrt, prod


def primes(limit):
    return [p for p in range(2, limit + 1)
            if all(p % k for k in range(2, isqrt(p) + 1))]


def check_weights(z, x):
    split = [p for p in primes(z) if p % 4 == 1]
    factors = {1: ()}
    for p in split:
        for d, fs in list(factors.items()):
            if p*d <= z:
                factors[p*d] = (*fs, p)
    g = {d: Fraction(3 ** len(fs), d) for d, fs in factors.items()}
    h = {d: prod(Fraction(3, p-3) for p in fs) for d, fs in factors.items()}
    total = sum(h.values())
    weights = {d: (-1) ** len(fs) * h[d] / (total*g[d]) *
               sum(h[v] for v in factors if v*d <= z and gcd(d,v) == 1)
               for d, fs in factors.items()}
    assert weights[1] == 1 and max(map(abs, weights.values())) == 1
    quadratic = sum(weights[d]*weights[e]*g[d]*g[e]/g[gcd(d,e)]
                    for d in factors for e in factors)
    assert quadratic == 1/total
    for d, fs in factors.items():
        actual = sum(all(n*(n*n+1) % p == 0 for p in fs) for n in range(1, x+1))
        assert abs(actual-x*g[d]) <= 3**len(fs)
    survivors = [n for n in range(1, x+1) if all(n*(n*n+1) % p for p in split)]
    weighted = sum(sum(weights[d] for d in factors if n*(n*n+1) % d == 0)**2
                   for n in range(1, x+1))
    assert len(survivors) <= weighted


def check_prime_classes():
    for size in (1, 2, 3):
        for fs in combinations((5, 13, 17), size):
            d = prod(fs)
            classes = [n for n in range(3, 4*d, 4) if (n*n+1) % d == 0]
            assert len(classes) == 2**size and all(gcd(n,4*d)==1 for n in classes)
    limit = 10000
    trial = primes(limit)
    count = 0
    for q in trial:
        if q % 4 != 3:
            continue
        value = (q*q+1)//2
        factors = []
        for p in trial:
            if p*p > value:
                break
            while value % p == 0:
                factors.append(p)
                value //= p
        if value > 1:
            factors.append(value)
        assert all(p % 4 == 1 for p in factors)
        if min(factors)**100 >= limit**23:
            assert len(factors) <= 8
            count += 1
    return count


if __name__ == "__main__":
    for cutoff in (19, 65, 91):
        check_weights(cutoff, 1200)
    print("Cuadráticas de Selberg verificadas con fracciones; supervivientes:", check_prime_classes())
