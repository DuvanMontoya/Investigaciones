"""Coteja el predictor impar con el signo clásico de los twists de y²=x³−x."""
from math import isqrt


def squarefree_factors(n):
    """Devuelve los primos de n, o None si n es divisible por un cuadrado."""
    factors = []
    for p in range(2, isqrt(n) + 1):
        if n % p == 0:
            n //= p
            if n % p == 0:
                return None
            factors.append(p)
    if n > 1:
        factors.append(n)
    return factors


def residue_counts(limit):
    """Sieve independently of trial factorization and count the classes modulo eight."""
    primes = bytearray([1]) * (limit + 1)
    primes[:2] = bytes(2)
    squarefree = bytearray([1]) * (limit + 1)
    inert = squarefree.copy()
    for p in range(2, limit + 1):
        if not primes[p]:
            continue
        if p * p <= limit:
            primes[p*p::p] = bytes((limit-p*p)//p + 1)
            squarefree[p*p::p*p] = bytes(limit//(p*p))
        if p % 4 != 3:
            inert[p::p] = bytes(limit//p)
    all_classes = [0] * 8
    inert_classes = [0] * 8
    for n in range(1, limit + 1):
        if squarefree[n]:
            all_classes[n % 8] += 1
            if n > 1 and inert[n]:
                inert_classes[n % 8] += 1
    return all_classes, inert_classes


def main():
    all_count = all_hits = inert_count = inert_hits = 0
    for n in range(1, 5001):
        factors = squarefree_factors(n)
        if factors is None:
            continue
        odd_sign = (-1) ** sum(p % 4 == 3 for p in factors)
        global_sign = 1 if n % 8 in (1, 2, 3) else -1
        hit = int(odd_sign == global_sign)
        all_count += 1
        all_hits += hit
        if factors and all(p % 4 == 3 for p in factors):
            inert_count += 1
            inert_hits += hit
    assert (all_hits, all_count) == (2028, 3042)
    assert (inert_hits, inert_count) == (357, 724)
    small, small_inert = residue_counts(5000)
    assert sum(small[a] for a in (1, 2, 6, 7)) == all_hits
    assert sum(small_inert[a] for a in (1, 7)) == inert_hits
    large, large_inert = residue_counts(10**6)
    assert large == [0, 101314, 101312, 101321, 0, 101322, 101328, 101329]
    assert large_inert == [0, 26374, 0, 30092, 0, 26479, 0, 30125]
    print("Hasta un millón: 405283/607926 y 56499/113070.")
    print(f"Todos los parámetros: {all_hits}/{all_count}")
    print(f"Solo primos inertes, n > 1: {inert_hits}/{inert_count}")


if __name__ == "__main__":
    main()
