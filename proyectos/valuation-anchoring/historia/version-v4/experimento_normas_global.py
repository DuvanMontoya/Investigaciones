#!/usr/bin/env python3
"""Experimento exacto para la familia R^2-c^2 en campos cuadraticos imaginarios.

Calcula N_Delta(R), el corrector H_loc, los observables crudo/normalizado
y compara sus medianas con la constante global demostrada C_Delta.
No requiere factorizacion individual de R^2-c^2.
"""
from __future__ import annotations

import csv
import math
from pathlib import Path
from typing import Dict, Iterable, List, Tuple

import numpy as np
from sympy import kronecker_symbol

DELTAS = (-3, -4, -7, -8, -11, -19, -43, -67, -163)


def spf_sieve(n: int) -> np.ndarray:
    spf = np.arange(n + 1, dtype=np.int64)
    spf[0] = 0
    if n >= 1:
        spf[1] = 1
    limit = int(math.isqrt(n))
    for p in range(2, limit + 1):
        if spf[p] == p:
            start = p * p
            vals = np.arange(start, n + 1, p, dtype=np.int64)
            mask = spf[vals] == vals
            spf[vals[mask]] = p
    return spf


def inert_kernel_table(delta: int, nmax: int, spf: np.ndarray) -> np.ndarray:
    kappa = np.ones(nmax + 1, dtype=np.int64)
    kappa[0] = 0
    inert_cache: Dict[int, bool] = {}
    for n in range(2, nmax + 1):
        p = int(spf[n])
        m = n // p
        is_inert = inert_cache.get(p)
        if is_inert is None:
            is_inert = int(kronecker_symbol(delta, p)) == -1
            inert_cache[p] = is_inert
        val = int(kappa[m])
        if is_inert:
            if val % p == 0:
                val //= p
            else:
                val *= p
        kappa[n] = val
    return kappa


def factor_using_spf(n: int, spf: np.ndarray) -> List[Tuple[int, int]]:
    out: List[Tuple[int, int]] = []
    while n > 1:
        p = int(spf[n])
        e = 0
        while n % p == 0:
            n //= p
            e += 1
        out.append((p, e))
    return out


def h_local_prime(delta: int, p: int, m: int) -> float:
    chi = int(kronecker_symbol(delta, p))
    if chi == 1:
        return 1.0
    if chi == -1:
        if p == 2:
            return (3 * (2**m) - 1) / (2 ** (m + 1))
        return (p**m * (p + 1) - 2) / (p**m * (p - 1))
    # ramificado
    if p >= 3:
        return p ** (-m)
    if delta == -4:
        return 2 ** (-m)
    if delta == -8:
        return 1.0 if m == 0 else 3 / (2**m)
    raise ValueError(f"Caso ramificado en 2 no implementado: Delta={delta}")


def h_local(delta: int, r: int, spf: np.ndarray) -> float:
    ans = 1.0
    for p, m in factor_using_spf(r, spf):
        ans *= h_local_prime(delta, p, m)
    return ans


def c_global_exact(delta: int) -> float:
    w = 6 if delta == -3 else 4 if delta == -4 else 2
    chi2 = int(kronecker_symbol(delta, 2))
    if chi2 == -1:
        tau2 = 2.0
    elif chi2 == 1:
        tau2 = 1.0
    elif delta == -4:
        tau2 = 3.0
    elif delta == -8:
        tau2 = 2.0
    else:
        raise ValueError(delta)
    odd_ram_product = 1.0
    d = abs(delta)
    p = 3
    while p * p <= d:
        if d % p == 0:
            odd_ram_product *= (p + 1) / (p - 1)
            while d % p == 0:
                d //= p
        p += 2
    if d > 1 and d % 2 == 1:
        odd_ram_product *= (d + 1) / (d - 1)
    return 2 * tau2 * odd_ram_product / (w * math.sqrt(abs(delta)))


def quantiles(values: Iterable[float]) -> Tuple[float, float]:
    arr = np.asarray(list(values), dtype=float)
    med = float(np.median(arr))
    q1, q3 = np.percentile(arr, [25, 75])
    return med, float(q3 - q1)


def main() -> None:
    outdir = Path(__file__).resolve().parent
    rs = [10007 + 997 * j for j in range(1000000) if 10007 + 997 * j <= 199437]
    max_r = max(rs)
    spf = spf_sieve(2 * max_r)
    detail_rows = []
    summary_rows = []

    for delta in DELTAS:
        kappa = inert_kernel_table(delta, 2 * max_r, spf)
        raw_tail: List[float] = []
        loc_tail: List[float] = []
        for r in rs:
            left = kappa[r - 1 : 0 : -1]
            right = kappa[r + 1 : 2 * r]
            n_delta = int(np.count_nonzero(left == right))
            h = h_local(delta, r, spf)
            raw = n_delta * math.log(r) / r
            loc = raw / h
            if r >= 100000:
                raw_tail.append(raw)
                loc_tail.append(loc)
            detail_rows.append(
                {
                    "Delta": delta,
                    "R": r,
                    "N_Delta": n_delta,
                    "H_loc": f"{h:.15g}",
                    "C_raw": f"{raw:.15g}",
                    "C_loc": f"{loc:.15g}",
                    "C_theory": f"{c_global_exact(delta):.15g}",
                }
            )
        med_raw, iqr_raw = quantiles(raw_tail)
        med_loc, iqr_loc = quantiles(loc_tail)
        summary_rows.append(
            {
                "Delta": delta,
                "median_C_raw": f"{med_raw:.12f}",
                "IQR_C_raw": f"{iqr_raw:.12f}",
                "median_C_loc": f"{med_loc:.12f}",
                "IQR_C_loc": f"{iqr_loc:.12f}",
                "IQR_ratio": f"{iqr_loc/iqr_raw:.12f}",
                "C_theory": f"{c_global_exact(delta):.12f}",
                "relative_median_error": f"{(med_loc/c_global_exact(delta)-1):.12f}",
            }
        )
        print(f"Delta={delta:4d}: med loc={med_loc:.9f}, C={c_global_exact(delta):.9f}")

    with (outdir / "experimento_normas_global.csv").open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=detail_rows[0].keys())
        writer.writeheader()
        writer.writerows(detail_rows)
    with (outdir / "resumen_experimento_global.csv").open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=summary_rows[0].keys())
        writer.writeheader()
        writer.writerows(summary_rows)


if __name__ == "__main__":
    main()
