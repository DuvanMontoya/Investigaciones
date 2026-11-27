#!/usr/bin/env python3
"""Auditoría ampliada de la versión 3.0.

Comprueba dos extensiones del manuscrito:
1. la ley de normas de ideales en discriminantes cuadráticos fuera de clase uno;
2. los momentos de la distribución macroscópica de (R/X,c/R).

Las pruebas finitas no sustituyen las demostraciones.
"""
from __future__ import annotations

import csv
import math
from pathlib import Path

import mpmath as mp
import numpy as np
from sympy import kronecker_symbol, primerange

OUT = Path(__file__).resolve().parent
GENERAL_DELTAS = (5, 8, 12, 13, -15, -20, -24, -40)
CLASS_ONE = (-3, -4, -7, -8, -11, -19, -43, -67, -163)


def spf_sieve(n: int) -> np.ndarray:
    spf = np.arange(n + 1, dtype=np.int64)
    spf[0] = 0
    if n:
        spf[1] = 1
    for p in range(2, int(math.isqrt(n)) + 1):
        if spf[p] == p:
            vals = np.arange(p * p, n + 1, p, dtype=np.int64)
            mask = spf[vals] == vals
            spf[vals[mask]] = p
    return spf


def inert_kernel_table(delta: int, nmax: int, spf: np.ndarray) -> np.ndarray:
    kappa = np.ones(nmax + 1, dtype=np.int64)
    kappa[0] = 0
    inert_cache: dict[int, bool] = {}
    for n in range(2, nmax + 1):
        p = int(spf[n])
        rest = n // p
        inert = inert_cache.setdefault(p, int(kronecker_symbol(delta, p)) == -1)
        v = int(kappa[rest])
        if inert:
            v = v // p if v % p == 0 else v * p
        kappa[n] = v
    return kappa


def prime_divisors(n: int) -> list[int]:
    n = abs(n)
    out: list[int] = []
    p = 2
    while p * p <= n:
        if n % p == 0:
            out.append(p)
            while n % p == 0:
                n //= p
        p += 1
    if n > 1:
        out.append(n)
    return out


def l_one(delta: int) -> float:
    # For a nonprincipal primitive character modulo q, periodicity and
    # sum chi(a)=0 give L(1,chi)=-(1/q) sum chi(a) psi(a/q).
    q = abs(delta)
    mp.mp.dps = 50
    total = mp.mpf("0")
    for a in range(1, q + 1):
        chi_a = int(kronecker_symbol(delta, a))
        if chi_a:
            total -= chi_a * mp.digamma(mp.mpf(a) / q) / q
    return float(total)


def a_constant(delta: int, prime_bound: int = 300_000) -> float:
    # K_Delta^2 and A_Delta as in the theorem. The omitted Euler tail is O(1/B).
    prod_k = 1.0
    prod_a = 1.0
    for p in primerange(2, prime_bound + 1):
        if int(kronecker_symbol(delta, p)) == -1:
            prod_k /= 1.0 - p ** -2
            prod_a *= 1.0 + p ** -2
    for p in prime_divisors(delta):
        prod_k /= 1.0 - 1.0 / p
    k2 = l_one(delta) * prod_k / math.pi
    eta = 0.7 if int(kronecker_symbol(delta, 2)) == -1 else 0.5
    return eta * k2 * prod_a


def write_csv(filename: str, rows: list[dict]) -> None:
    with (OUT / filename).open('w', newline='', encoding='utf-8') as f:
        writer = csv.DictWriter(f, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)


def audit_general(max_x: int = 4000) -> list[dict]:
    checks = (1000, 2500, 4000)
    spf = spf_sieve(2 * max_x)
    rows: list[dict] = []
    for delta in GENERAL_DELTAS:
        kappa = inert_kernel_table(delta, 2 * max_x, spf)
        total = 0
        a = a_constant(delta)
        for r in range(2, max_x + 1):
            total += int(np.count_nonzero(kappa[r - 1:0:-1] == kappa[r + 1:2*r]))
            if r in checks:
                scaled = total * math.log(r) / (r * r)
                rows.append({
                    'Delta': delta,
                    'X': r,
                    'S_exact': total,
                    'scaled_S': scaled,
                    'A_theory_approx': a,
                    'ratio': scaled / a,
                })
    return rows


def audit_moments(x: int = 5000) -> list[dict]:
    spf = spf_sieve(2 * x)
    rows: list[dict] = []
    for delta in CLASS_ONE:
        kappa = inert_kernel_table(delta, 2 * x, spf)
        count = 0
        sum_u = sum_t = sum_ut = sum_u2 = sum_t2 = 0.0
        for r in range(2, x + 1):
            mask = kappa[r - 1:0:-1] == kappa[r + 1:2*r]
            cs = np.nonzero(mask)[0].astype(np.float64) + 1.0
            n = cs.size
            if not n:
                continue
            u = r / x
            t = cs / r
            count += n
            sum_u += n * u
            sum_t += float(t.sum())
            sum_ut += u * float(t.sum())
            sum_u2 += n * u * u
            sum_t2 += float((t*t).sum())
        eu = sum_u / count
        et = sum_t / count
        eut = sum_ut / count
        rows.append({
            'Delta': delta,
            'X': x,
            'successful_pairs': count,
            'E_R_over_X': eu,
            'limit_E_R_over_X': 2/3,
            'E_c_over_R': et,
            'limit_E_c_over_R': 1/2,
            'E_product': eut,
            'limit_E_product': 1/3,
            'covariance': eut - eu*et,
            'E_R_over_X_sq': sum_u2/count,
            'limit_E_R_over_X_sq': 1/2,
            'E_c_over_R_sq': sum_t2/count,
            'limit_E_c_over_R_sq': 1/3,
        })
    return rows


def main() -> None:
    general = audit_general()
    moments = audit_moments()
    write_csv('auditoria_campos_generales.csv', general)
    write_csv('auditoria_momentos.csv', moments)
    max_cov = max(abs(float(r['covariance'])) for r in moments)
    print(f'Filas campos generales: {len(general)}')
    print(f'Filas momentos: {len(moments)}')
    print(f'Máxima covarianza empírica absoluta: {max_cov:.6g}')


if __name__ == '__main__':
    main()
