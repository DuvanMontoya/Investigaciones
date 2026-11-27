"""Comprueba el espectro por coordenadas y las tablas por dos cribas de divisibilidad."""
import argparse
from fractions import Fraction
from math import gcd, isqrt, lcm

# X, suma exacta de C(R), número de entradas inertes, número de salidas primas.
TABLE = [
    (1000, 4524, 201, 41), (10000, 59884, 1680, 258),
    (100000, 745744, 14902, 1661), (1000000, 8922568, 135124, 12146),
    (5000000, 49736024, 636229, 50693), (10000000, 103885900, 1243370, 94329),
    (20000000, 216596388, 2431863, 176143),
]


def erase(mask, start, step):
    if start < len(mask):
        mask[start::step] = bytes(1 + (len(mask)-1-start)//step)


def finite_checks(limit):
    for radius in range(1, limit+1):
        spec = [v for v in range(1, 2*radius) if isqrt(v*(2*radius-v))**2 == v*(2*radius-v)]
        n, p, split, count = radius, 2, 1, 1
        while p <= n:
            exponent = 0
            while n % p == 0:
                n //= p
                exponent += 1
            if p % 4 == 1:
                split *= p**exponent
                count *= 2*exponent+1
            p += 1
        assert len(spec) == 2*count-1
        assert gcd(*spec) == radius//split
        assert lcm(*(Fraction(v, radius).denominator for v in spec)) == split


def check_tables(checkpoints):
    limit = checkpoints[-1][0]
    prime = bytearray([1])*(limit+1)
    prime[0:2] = bytes(2)
    for p in range(2, isqrt(limit)+1):
        if prime[p]:
            erase(prime, p*p, p)

    # h = Phi * Möbius: h(p^e)=2 for split p and e>=1, zero otherwise.
    h = bytearray([1])*(limit+1)
    inert = h.copy()
    erase(inert, 0, 2)
    erase(h, 0, 2)
    double = bytes((2*j) % 256 for j in range(256))
    # In this table (limit <= 20 million), at most six different split primes divide n.
    candidate = bytearray([1])*(limit+1)
    candidate[0:2] = bytes(2)
    largest_factor = isqrt((limit**2+1)//2)
    for p in range(3, limit+1, 2):
        if not prime[p]:
            continue
        if p % 4 == 3:
            erase(h, p, p)
            continue
        h[p::p] = h[p::p].translate(double)
        erase(inert, p, p)
        if p > largest_factor:
            continue
        nonresidue = 2
        while pow(nonresidue, (p-1)//2, p) == 1:
            nonresidue += 1
        root = pow(nonresidue, (p-1)//4, p)
        for start in (root, p-root):
            # A prime value T(n)=p must survive division by itself.
            if start*start+1 == 2*p:
                start += p
            erase(candidate, start, p)

    for end, total, n_inert, n_prime in checkpoints:
        # Sum Phi(n) by grouping equal values of floor(end / divisor).
        phi = 0
        lo = 1
        while lo <= end:
            quotient = end//lo
            hi = end//quotient
            phi += quotient * sum(h[lo:hi+1])
            lo = hi+1
        assert 2*phi-end == total
        assert sum(inert[:end+1]) == n_inert
        assert sum(a and b for a,b in zip(inert[1:end+1:2], candidate[1:end+1:2])) == n_prime
        print(end, total, n_inert, n_prime)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--completo", action="store_true", help="Recalcular la tabla hasta 20 millones.")
    args = parser.parse_args()
    finite_checks(1500)
    check_tables(TABLE if args.completo else TABLE[:3])
