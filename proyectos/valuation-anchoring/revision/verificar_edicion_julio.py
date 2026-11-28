"""Reproduce las 45 celdas del experimento de julio desde las definiciones."""
from fractions import Fraction
from math import log
from pathlib import Path
import re

import numpy as np
from sympy import factorint, kronecker_symbol, primerange


def response(discriminant, prime, order):
    character = kronecker_symbol(discriminant, prime)
    if character == 1:
        return Fraction(1)
    if character == 0:
        numerator = 3 if discriminant == -8 and order else 1
        return Fraction(numerator, prime**order)
    if prime == 2:
        return Fraction(3*2**order-1, 2**(order+1))
    return Fraction(prime**order*(prime+1)-2, prime**order*(prime-1))


def inert_kernels(limit, discriminant, primes):
    kernels = np.ones(limit+1, dtype=np.int64)
    modulus = abs(discriminant)
    characters = [int(kronecker_symbol(discriminant, residue)) for residue in range(modulus)]
    for prime in primes:
        if characters[prime % modulus] != -1:
            continue
        power = prime
        multiply = True
        while power <= limit:
            if multiply:
                kernels[power::power] *= prime
            else:
                kernels[power::power] //= prime
            multiply = not multiply
            power *= prime
    return kernels


def quartile_series(values):
    low, median, high = np.quantile(values, [0.25, 0.5, 0.75], method="linear")
    return median, high-low


def check_ramified_strata(discriminant):
    ramified = next(iter(factorint(abs(discriminant))))
    limit = 257
    local = [Fraction(1)] * (limit+1)
    for n in range(1, limit+1):
        for prime, order in factorint(n).items():
            local[n] *= response(discriminant, prime, order)
    for exponent in (-2, -1, 1):
        weighted = [value**exponent for value in local]
        total = sum(weighted[1:])
        coprime = [Fraction(0)]
        for n in range(1, limit+1):
            coprime.append(coprime[-1] + (weighted[n] if n % ramified else 0))
        stratified = coprime[limit]
        power = ramified
        kappa = 3 if discriminant == -8 else 1
        while power <= limit:
            stratified += Fraction(kappa, power)**exponent * coprime[limit//power]
            power *= ramified
        assert stratified == total, (discriminant, exponent)


def check():
    radii = list(range(10007, 199438, 997))
    assert len(radii) == 191
    radii = [r for r in radii if r >= 100000]
    assert len(radii) == 100
    primes = list(primerange(2, 2*max(radii)+1))
    manuscript = Path(__file__).with_name("anclaje_edicion_julio.tex").read_text(encoding="utf8")
    table = manuscript.split("tab:experiment}", 1)[1].split("bottomrule", 1)[0]
    entries = re.findall(r"^(-\d+)\s*&([\d.& ]+)", table, flags=re.MULTILINE)
    assert len(entries) == 9
    for delta, cells in entries:
        discriminant = int(delta)
        check_ramified_strata(discriminant)
        kernels = inert_kernels(2*max(radii), discriminant, primes)
        raw, normalized = [], []
        for r in radii:
            count = np.count_nonzero(kernels[1:r] == kernels[2*r-1:r:-1])
            factor = Fraction(1)
            for prime, order in factorint(r).items():
                factor *= response(discriminant, prime, order)
            raw.append(count*log(r)/r)
            normalized.append(raw[-1]/float(factor))
        median, spread = quartile_series(raw)
        adjusted_median, adjusted_spread = quartile_series(normalized)
        results = (median, spread, adjusted_median, adjusted_spread, adjusted_spread/spread)
        computed = [f"{value:.3f}" for value in results]
        assert computed == cells.strip().split("&"), (delta, computed, cells)
    print("45 celdas verificadas para nueve discriminantes y cien radios por campo. Comprobadas 27 identidades de estratificación.")


if __name__ == "__main__":
    check()
