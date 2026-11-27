#!/usr/bin/env python3
"""Auditoría independiente del núcleo inerte, primer momento e H_loc.

No usa los scripts de la Versión 4. Las identidades se verifican exactamente;
las comparaciones asintóticas emplean un producto de Euler truncado y se
presentan solo como evidencia numérica.
"""
from __future__ import annotations

import csv
import math
from pathlib import Path
from typing import Iterable

import numpy as np
from mpmath import mp
from sympy import kronecker_symbol

OUT = Path(__file__).resolve().parent
MAX_X = 5_000
DELTAS = (-3, -4, -7, -8, -11, -19, -43, -67, -163, -15, -20, 5, 8, 12, 13)
CHECK_X = (500, 1_000, 2_000, 5_000)


def spf_sieve(n: int) -> np.ndarray:
    spf = np.arange(n + 1, dtype=np.int64)
    if n >= 1:
        spf[1] = 1
    for p in range(2, int(math.isqrt(n)) + 1):
        if spf[p] == p:
            for q in range(p * p, n + 1, p):
                if spf[q] == q:
                    spf[q] = p
    return spf


def inert_kernel(delta: int, nmax: int, spf: np.ndarray) -> np.ndarray:
    kappa = np.ones(nmax + 1, dtype=np.int64)
    kappa[0] = 0
    chi_cache: dict[int, int] = {}
    for n in range(2, nmax + 1):
        p = int(spf[n])
        chi = chi_cache.setdefault(p, int(kronecker_symbol(delta, p)))
        rest = n // p
        val = int(kappa[rest])
        if chi == -1:
            val = val // p if val % p == 0 else val * p
        kappa[n] = val
    return kappa


NTT_MOD = 998_244_353
NTT_ROOT = 3


def _ntt(values: list[int], invert: bool) -> None:
    """In-place number-theoretic transform modulo NTT_MOD."""
    n = len(values)
    j = 0
    for i in range(1, n):
        bit = n >> 1
        while j & bit:
            j ^= bit
            bit >>= 1
        j ^= bit
        if i < j:
            values[i], values[j] = values[j], values[i]
    length = 2
    while length <= n:
        root = pow(NTT_ROOT, (NTT_MOD - 1) // length, NTT_MOD)
        if invert:
            root = pow(root, NTT_MOD - 2, NTT_MOD)
        half = length // 2
        for base in range(0, n, length):
            w = 1
            for j in range(base, base + half):
                u = values[j]
                v = values[j + half] * w % NTT_MOD
                values[j] = (u + v) % NTT_MOD
                values[j + half] = (u - v) % NTT_MOD
                w = w * root % NTT_MOD
        length <<= 1
    if invert:
        inv_n = pow(n, NTT_MOD - 2, NTT_MOD)
        for i, value in enumerate(values):
            values[i] = value * inv_n % NTT_MOD


def exact_convolution_indicator(a: np.ndarray) -> np.ndarray:
    """Exact self-convolution of a 0/1 array using one NTT prime.

    Every coefficient is at most len(a), which is strictly smaller than the
    modulus in this audit, so the modular result is the ordinary integer result.
    """
    needed = 2 * len(a) - 1
    size = 1
    while size < needed:
        size <<= 1
    if size > 1 << 23 or len(a) >= NTT_MOD:
        raise ValueError("NTT range not certified")
    values = [int(x) for x in a] + [0] * (size - len(a))
    _ntt(values, False)
    values = [x * x % NTT_MOD for x in values]
    _ntt(values, True)
    result = np.array(values[:needed], dtype=np.int64)
    if int(result.max(initial=0)) > len(a):
        raise ArithmeticError("coefficient bound violated")
    return result


def squarefree_inert_kernels(delta: int, nmax: int, spf: np.ndarray) -> list[int]:
    ans = [1]
    for n in range(2, nmax + 1):
        m = n
        ok = True
        while m > 1:
            p = int(spf[m])
            e = 0
            while m % p == 0:
                m //= p
                e += 1
            if e != 1 or int(kronecker_symbol(delta, p)) != -1:
                ok = False
                break
        if ok:
            ans.append(n)
    return ans


def n_by_kernel_slices(kappa: np.ndarray, xmax: int) -> np.ndarray:
    values = np.zeros(xmax + 1, dtype=np.int64)
    for R in range(2, xmax + 1):
        values[R] = int(np.count_nonzero(kappa[R - 1 : 0 : -1] == kappa[R + 1 : 2 * R]))
    return values


def n_by_q(delta: int, b: np.ndarray, xmax: int, spf: np.ndarray) -> np.ndarray:
    conv = exact_convolution_indicator(b)
    r = conv[: 2 * xmax + 1]
    diag = np.zeros_like(r)
    diag[2::2] = b[1 : len(r[2::2]) + 1]
    q = (r - diag) // 2
    out = np.zeros(xmax + 1, dtype=np.int64)
    for d in squarefree_inert_kernels(delta, 2 * xmax, spf):
        if d % 2 == 0:
            mmax = 2 * xmax // d
            for n in range(1, mmax + 1):
                R = d * n // 2
                if d * n % 2 == 0 and R <= xmax:
                    out[R] += q[n]
        else:
            for k in range(1, xmax // d + 1):
                out[d * k] += q[2 * k]
    return out


def primes_up_to(n: int, spf: np.ndarray) -> Iterable[int]:
    for p in range(2, n + 1):
        if spf[p] == p:
            yield p


def L1_exact_periodic(delta: int) -> float:
    """Evaluate L(1, chi_delta) from one character period and digamma.

    Since sum_{a mod q} chi(a)=0,
      L(1,chi)=-(1/q) sum_{a=1}^q chi(a) psi(a/q).
    This avoids a slowly convergent truncation and uses 50-digit arithmetic.
    """
    q = abs(delta)
    mp.dps = 50
    total = mp.mpf("0")
    for a in range(1, q + 1):
        chi = int(kronecker_symbol(delta, a))
        if chi:
            total -= mp.mpf(chi) * mp.digamma(mp.mpf(a) / q) / q
    return float(total)


def A_approx(delta: int, spf: np.ndarray, pmax: int = 100_000) -> float:
    L1 = L1_exact_periodic(delta)
    eta = 0.7 if int(kronecker_symbol(delta, 2)) == -1 else 0.5
    prod = 1.0
    for p in primes_up_to(pmax, spf):
        chi = int(kronecker_symbol(delta, p))
        if chi == -1:
            prod *= (1.0 + p**-2) / (1.0 - p**-2)
        elif chi == 0:
            prod *= 1.0 / (1.0 - 1.0 / p)
    return eta * L1 / math.pi * prod


def factorization(n: int, spf: np.ndarray) -> list[tuple[int, int]]:
    out = []
    while n > 1:
        p = int(spf[n])
        e = 0
        while n % p == 0:
            n //= p
            e += 1
        out.append((p, e))
    return out


def is_ideal_norm_by_factorization(delta: int, n: int, spf: np.ndarray) -> bool:
    """Independent criterion: inert prime exponents must be even."""
    for p, e in factorization(n, spf):
        if int(kronecker_symbol(delta, p)) == -1 and e % 2:
            return False
    return True


def h_mean_constants_approx(delta: int, spf: np.ndarray, pmax: int = 100_000) -> tuple[float, float]:
    m1 = 1.0
    m2 = 1.0
    for p in primes_up_to(pmax, spf):
        chi = int(kronecker_symbol(delta, p))
        if p == 2:
            if chi == -1:
                m1 *= 7.0 / 6.0
                m2 *= 39.0 / 28.0
            elif delta == -4:
                m1 *= 2.0 / 3.0
                m2 *= 4.0 / 7.0
            elif delta == -8:
                m1 *= 1.0
                m2 *= 8.0 / 7.0
        elif chi == -1:
            m1 *= (p * p + 1.0) / (p * p - 1.0)
            m2 *= (p**4 - p**3 + 4 * p**2 - p + 1.0) / (p**4 - p**3 - p + 1.0)
        elif chi == 0:
            m1 *= p / (p + 1.0)
            m2 *= p * p / (p * p + p + 1.0)
    return m1, m2


def h_local(delta: int, n: int, spf: np.ndarray) -> float:
    ans = 1.0
    for p, m in factorization(n, spf):
        chi = int(kronecker_symbol(delta, p))
        if chi == 1:
            h = 1.0
        elif chi == -1 and p >= 3:
            h = (p**m * (p + 1) - 2) / (p**m * (p - 1))
        elif chi == -1 and p == 2:
            h = (3 * 2**m - 1) / 2 ** (m + 1)
        elif delta == -4 and p == 2:
            h = 2.0 ** (-m)
        elif delta == -8 and p == 2:
            h = 3.0 / 2**m
        elif chi == 0 and p >= 3:
            h = p ** (-m)
        else:
            raise ValueError((delta, p, m, chi))
        ans *= h
    return ans


def weighted_moments(delta: int, xmax: int, spf: np.ndarray) -> dict[str, object]:
    """Exact finite weighted moments of successful pairs up to xmax."""
    kappa = inert_kernel(delta, 2 * xmax, spf)
    count = 0
    sum_u = sum_t = sum_ut = sum_u2 = sum_t2 = 0.0
    for R in range(2, xmax + 1):
        mask = kappa[R - 1 : 0 : -1] == kappa[R + 1 : 2 * R]
        cs = np.nonzero(mask)[0].astype(np.float64) + 1.0
        n = len(cs)
        if not n:
            continue
        u = R / xmax
        ts = cs / R
        count += n
        sum_u += n * u
        sum_t += float(ts.sum())
        sum_ut += u * float(ts.sum())
        sum_u2 += n * u * u
        sum_t2 += float(np.dot(ts, ts))
    mean_u = sum_u / count
    mean_t = sum_t / count
    mean_ut = sum_ut / count
    return {
        "Delta": delta,
        "X": xmax,
        "successful_pairs": count,
        "mean_R_over_X": f"{mean_u:.12g}",
        "target_mean_R_over_X": f"{2/3:.12g}",
        "mean_c_over_R": f"{mean_t:.12g}",
        "target_mean_c_over_R": f"{1/2:.12g}",
        "covariance": f"{mean_ut - mean_u * mean_t:.12g}",
        "target_covariance": "0",
        "mean_R_over_X_sq": f"{sum_u2/count:.12g}",
        "target_mean_R_over_X_sq": f"{1/2:.12g}",
        "mean_c_over_R_sq": f"{sum_t2/count:.12g}",
        "target_mean_c_over_R_sq": f"{1/3:.12g}",
    }


def main() -> None:
    spf = spf_sieve(max(160_000, 2 * MAX_X))
    moment_rows: list[dict[str, object]] = []
    identity_rows: list[dict[str, object]] = []
    rq_rows: list[dict[str, object]] = []
    h_rows: list[dict[str, object]] = []
    weighted_rows: list[dict[str, object]] = []

    for delta in DELTAS:
        kappa = inert_kernel(delta, 2 * MAX_X, spf)
        b = (kappa == 1).astype(np.int64)
        b[0] = 0

        conv_check = exact_convolution_indicator(b)
        r_check = conv_check[: 2 * MAX_X + 1]
        diagonal_check = np.zeros_like(r_check)
        diagonal_check[2::2] = b[1 : len(diagonal_check[2::2]) + 1]
        rq_mismatches = 0
        for n in range(2, 501):
            direct_r = sum(int(b[a] and b[n - a]) for a in range(1, n))
            direct_q = sum(int(a < n - a and b[a] and b[n - a]) for a in range(1, n))
            formula_q = (int(r_check[n]) - (int(b[n // 2]) if n % 2 == 0 else 0)) // 2
            if direct_r != int(r_check[n]) or direct_q != formula_q:
                rq_mismatches += 1
        if np.any((r_check - diagonal_check) % 2) or np.any(r_check - diagonal_check < 0):
            raise AssertionError((delta, "r-q parity/nonnegativity"))
        rq_rows.append(
            {
                "Delta": delta,
                "n_checked_direct": 499,
                "NTT_modulus": NTT_MOD,
                "max_convolution_coefficient": int(r_check.max()),
                "mismatches": rq_mismatches,
            }
        )
        if rq_mismatches:
            raise AssertionError((delta, "r-q", rq_mismatches))

        n_kernel = n_by_kernel_slices(kappa, MAX_X)
        n_q = n_by_q(delta, b, MAX_X, spf)
        mismatches = np.nonzero(n_kernel != n_q)[0]
        if len(mismatches):
            raise AssertionError((delta, mismatches[:10]))

        # Direct indicator check for a dense initial range.
        direct_bad = 0
        for R in range(2, 401):
            direct = sum(is_ideal_norm_by_factorization(delta, (R - c) * (R + c), spf) for c in range(1, R))
            if direct != int(n_kernel[R]):
                direct_bad += 1
        identity_rows.append(
            {
                "Delta": delta,
                "R_checked_kernel_vs_q": MAX_X - 1,
                "R_checked_direct_indicator": 399,
                "mismatches": int(len(mismatches) + direct_bad),
            }
        )

        A = A_approx(delta, spf)
        cumulative = np.cumsum(n_kernel.astype(object))
        for X in CHECK_X:
            observed = float(cumulative[X]) * math.log(X) / X**2
            moment_rows.append(
                {
                    "Delta": delta,
                    "X": X,
                    "S_log_over_X2": f"{observed:.12g}",
                    "A_truncated": f"{A:.12g}",
                    "ratio": f"{observed / A:.12g}",
                    "Euler_prime_cutoff": 100_000,
                    "L1_method": "finite digamma identity (50 dps)",
                }
            )

        if delta in (-3, -4, -7, -8, -11, -19, -43, -67, -163):
            hs = np.array([h_local(delta, n, spf) for n in range(1, MAX_X + 1)])
            m1_theory, m2_theory = h_mean_constants_approx(delta, spf)
            for X in CHECK_X:
                h1 = float(hs[:X].mean())
                h2 = float(np.mean(hs[:X] ** 2))
                h_rows.append(
                    {
                        "Delta": delta,
                        "X": X,
                        "mean_H_empirical": f"{h1:.12g}",
                        "mean_H_theory_truncated": f"{m1_theory:.12g}",
                        "ratio_H": f"{h1/m1_theory:.12g}",
                        "mean_H2_empirical": f"{h2:.12g}",
                        "mean_H2_theory_truncated": f"{m2_theory:.12g}",
                        "ratio_H2": f"{h2/m2_theory:.12g}",
                        "Euler_prime_cutoff": 100_000,
                    }
                )

    for delta in (-3, -4, -7, -8, -11, -19, -43, -67, -163):
        for X in (500, 1_000):
            weighted_rows.append(weighted_moments(delta, X, spf))

    for name, rows in [
        ("auditoria_primer_momento_v5.csv", moment_rows),
        ("auditoria_identidades_globales_v5.csv", identity_rows),
        ("auditoria_r_q_v5.csv", rq_rows),
        ("auditoria_medias_H_v5.csv", h_rows),
        ("auditoria_ley_ponderada_v5.csv", weighted_rows),
    ]:
        with (OUT / name).open("w", newline="", encoding="utf-8") as fh:
            writer = csv.DictWriter(fh, fieldnames=list(rows[0]))
            writer.writeheader()
            writer.writerows(rows)

    print(
        f"primer momento: {len(moment_rows)}; identidades: {len(identity_rows)}; "
        f"r-q: {len(rq_rows)}; H: {len(h_rows)}; ponderada: {len(weighted_rows)}"
    )


if __name__ == "__main__":
    main()
