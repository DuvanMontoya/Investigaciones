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
    print(f"Todos los parámetros: {all_hits}/{all_count}")
    print(f"Solo primos inertes, n > 1: {inert_hits}/{inert_count}")


if __name__ == "__main__":
    main()
