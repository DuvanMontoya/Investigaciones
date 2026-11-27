#!/usr/bin/env python3
"""Auditoría independiente del segundo momento para Delta=-4.

La convolución se calcula exactamente mediante una transformada
número-teórica módulo 998244353; cada coeficiente es menor que el módulo. Se
verifica por convolución directa para n <= 500. El conteo N se reconstruye por
núcleos y se contrasta con la definición y con factorización independiente.
"""
from __future__ import annotations

import csv
import math
from pathlib import Path

import numpy as np

OUT = Path(__file__).resolve().parent
MAX_X = 30_000
CHECKS = (1_000, 2_000, 5_000, 10_000, 20_000, 30_000)
TRUNC = (1, 3, 10, 30, 100, 300, 1_000)


def spf_sieve(n: int) -> np.ndarray:
    spf = np.arange(n + 1, dtype=np.int64)
    spf[1] = 1
    for p in range(2, int(math.isqrt(n)) + 1):
        if spf[p] == p:
            for q in range(p * p, n + 1, p):
                if spf[q] == q:
                    spf[q] = p
    return spf


def kappa_minus4(nmax: int, spf: np.ndarray) -> np.ndarray:
    k = np.ones(nmax + 1, dtype=np.int64)
    k[0] = 0
    for n in range(2, nmax + 1):
        p = int(spf[n])
        x = int(k[n // p])
        if p % 4 == 3:
            x = x // p if x % p == 0 else x * p
        k[n] = x
    return k


NTT_MOD = 998_244_353
NTT_ROOT = 3


def _ntt(values: list[int], invert: bool) -> None:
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


def exact_square(a: np.ndarray) -> np.ndarray:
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
    if int(result.max()) > len(a):
        raise ArithmeticError("coefficient bound violated")
    return result


def kernels(nmax: int, spf: np.ndarray) -> list[int]:
    out = [1]
    for n in range(2, nmax + 1):
        m = n
        ok = True
        while m > 1:
            p = int(spf[m])
            e = 0
            while m % p == 0:
                m //= p
                e += 1
            if e != 1 or p % 4 != 3:
                ok = False
                break
        if ok:
            out.append(n)
    return out


def add_d(target: np.ndarray, q: np.ndarray, d: int) -> None:
    xmax = len(target) - 1
    if d % 2 == 0:
        for n in range(1, 2 * xmax // d + 1):
            if d * n % 2 == 0:
                target[d * n // 2] += q[n]
    else:
        for k in range(1, xmax // d + 1):
            target[d * k] += q[2 * k]


def h_minus4(n: int, spf: np.ndarray) -> float:
    ans = 1.0
    while n > 1:
        p = int(spf[n])
        e = 0
        while n % p == 0:
            n //= p
            e += 1
        if p == 2:
            ans *= 2.0 ** (-e)
        elif p % 4 == 3:
            ans *= (p**e * (p + 1) - 2) / (p**e * (p - 1))
    return ans


def is_sum_of_two_squares_support(n: int, spf: np.ndarray) -> bool:
    """Independent factorisation criterion for the support of sums of two squares."""
    while n > 1:
        p = int(spf[n])
        exponent = 0
        while n % p == 0:
            n //= p
            exponent += 1
        if p % 4 == 3 and exponent % 2:
            return False
    return True


def main() -> None:
    spf = spf_sieve(max(2 * MAX_X, 500**2))
    kappa = kappa_minus4(2 * MAX_X, spf)
    b = (kappa == 1).astype(np.int64)
    b[0] = 0
    conv = exact_square(b)
    r = conv[: 2 * MAX_X + 1]

    for n in range(2, 501):
        direct = sum(int(b[a] and b[n - a]) for a in range(1, n))
        if direct != int(r[n]):
            raise AssertionError(("r", n, direct, int(r[n])))

    diagonal = np.zeros_like(r)
    diagonal[2::2] = b[1 : len(diagonal[2::2]) + 1]
    if np.any((r - diagonal) % 2):
        raise AssertionError("r-q parity")
    q = (r - diagonal) // 2
    if np.any(q < 0):
        raise AssertionError("negative q")

    ks = kernels(2 * MAX_X, spf)
    exact = np.zeros(MAX_X + 1, dtype=np.int64)
    trunc = {D: np.zeros(MAX_X + 1, dtype=np.int64) for D in TRUNC}
    for d in ks:
        add_d(exact, q, d)
        for D in TRUNC:
            if d <= D:
                add_d(trunc[D], q, d)

    for R in list(range(2, 1001)) + [2_003, 7_777, MAX_X]:
        direct = int(np.count_nonzero(kappa[R - 1 : 0 : -1] == kappa[R + 1 : 2 * R]))
        if direct != int(exact[R]):
            raise AssertionError(("N", R, direct, int(exact[R])))

    for R in range(2, 501):
        direct_factorisation = sum(
            is_sum_of_two_squares_support((R - c) * (R + c), spf)
            for c in range(1, R)
        )
        if direct_factorisation != int(exact[R]):
            raise AssertionError(("N-factorisation", R, direct_factorisation, int(exact[R])))

    energy = np.cumsum(r.astype(object) ** 2)
    rows = []
    for X in CHECKS:
        values = exact[2 : X + 1].astype(float)
        indices = np.arange(2, X + 1, dtype=np.int64)
        h = np.array([h_minus4(int(n), spf) for n in indices])
        mu = 0.75 * h * indices / np.log(indices)
        scale = math.log(X) ** 2 / X**3
        row: dict[str, object] = {
            "X": X,
            "energy_at_2X_scaled_on_2X": f"{float(energy[2*X] * math.log(2*X)**2 / (2*X)**3):.12g}",
            "second_moment_scaled": f"{float(np.dot(values, values) * scale):.12g}",
            "mixed_N_mu_scaled": f"{float(np.dot(values, mu) * scale):.12g}",
            "H_model_second_scaled": f"{float(np.dot(mu, mu) * scale):.12g}",
            "centered_second_scaled": f"{float(np.dot(values - mu, values - mu) * scale):.12g}",
            "first_moment_scaled": f"{float(values.sum() * math.log(X) / X**2):.12g}",
        }
        for D in TRUNC:
            diff = (exact[2 : X + 1] - trunc[D][2 : X + 1]).astype(float)
            row[f"tail_L2_scaled_D_{D}"] = f"{float(np.dot(diff, diff) * scale):.12g}"
        rows.append(row)

    with (OUT / "auditoria_segundo_momento_v5.csv").open("w", newline="", encoding="utf-8") as fh:
        writer = csv.DictWriter(fh, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)

    cross_rows = []
    for d, e in [(1, 1), (1, 3), (3, 3), (3, 7), (3, 11), (7, 11)]:
        ell = math.lcm(d, e)
        s = math.gcd(ell, 2)
        alpha = 2 * ell // (s * d)
        beta = 2 * ell // (s * e)
        for M in (500, 1_000, 2_000):
            if max(alpha, beta) * M > 2 * MAX_X:
                continue
            total = sum(int(q[alpha * m]) * int(q[beta * m]) for m in range(1, M + 1))
            cross_rows.append(
                {
                    "d": d,
                    "e": e,
                    "lcm": ell,
                    "s": s,
                    "alpha": alpha,
                    "beta": beta,
                    "M": M,
                    "sum_qalpha_qbeta": total,
                    "scaled": f"{total * math.log(M)**2 / M**3:.12g}",
                }
            )
    with (OUT / "auditoria_correlaciones_nucleos_v5.csv").open("w", newline="", encoding="utf-8") as fh:
        writer = csv.DictWriter(fh, fieldnames=list(cross_rows[0]))
        writer.writeheader()
        writer.writerows(cross_rows)

    print(f"segundo momento: {len(rows)} filas; correlaciones: {len(cross_rows)} filas")


if __name__ == "__main__":
    main()
