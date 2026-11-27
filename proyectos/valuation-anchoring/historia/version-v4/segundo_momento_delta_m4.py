#!/usr/bin/env python3
"""Auditoria exacta/FFT del segundo momento para Delta=-4.

Calcula:
  * la energia aditiva E(Y)=sum_{n<=Y} r(n)^2, donde
    r(n)=#{a+b=n: a,b son sumas de dos cuadrados};
  * el conteo exacto N_{-4}(R) mediante la descomposicion por nucleo inerte;
  * segundos momentos truncados por d<=D y el observable centrado por H_loc.

La FFT solo se usa para obtener la convolucion entera r; el resultado se redondea
al entero mas cercano y se verifica en una ventana pequena por convolucion directa.
"""
from __future__ import annotations

import csv
import math
from pathlib import Path

import numpy as np

OUT = Path(__file__).resolve().parent
MAX_X = 30_000
MAX_Y = 2 * MAX_X
CHECKS = (2_000, 5_000, 10_000, 20_000, 30_000)
TRUNCATIONS = (1, 3, 10, 30, 100, 300, 1_000)


def spf_sieve(n: int) -> np.ndarray:
    spf = np.arange(n + 1, dtype=np.int64)
    spf[0] = 0
    spf[1] = 1
    for p in range(2, int(math.isqrt(n)) + 1):
        if spf[p] == p:
            values = np.arange(p * p, n + 1, p, dtype=np.int64)
            mask = spf[values] == values
            spf[values[mask]] = p
    return spf


def inert_kernel_minus4(nmax: int, spf: np.ndarray) -> np.ndarray:
    kappa = np.ones(nmax + 1, dtype=np.int64)
    kappa[0] = 0
    for n in range(2, nmax + 1):
        p = int(spf[n])
        rest = n // p
        value = int(kappa[rest])
        if p % 4 == 3:
            value = value // p if value % p == 0 else value * p
        kappa[n] = value
    return kappa


def squarefree_inert_kernels(nmax: int, spf: np.ndarray) -> list[int]:
    ok = np.ones(nmax + 1, dtype=bool)
    ok[0] = False
    for n in range(2, nmax + 1):
        m = n
        valid = True
        while m > 1:
            p = int(spf[m])
            exponent = 0
            while m % p == 0:
                m //= p
                exponent += 1
            if exponent > 1 or p % 4 != 3:
                valid = False
                break
        ok[n] = valid
    return np.nonzero(ok)[0].astype(int).tolist()


def h_local_minus4(r: int, spf: np.ndarray) -> float:
    ans = 1.0
    n = r
    while n > 1:
        p = int(spf[n])
        exponent = 0
        while n % p == 0:
            n //= p
            exponent += 1
        if p == 2:
            ans *= 2.0 ** (-exponent)
        elif p % 4 == 3:
            ans *= (p**exponent * (p + 1) - 2) / (p**exponent * (p - 1))
    return ans


def fft_convolution_indicator(indicator: np.ndarray) -> np.ndarray:
    size = 1
    needed = 2 * len(indicator) - 1
    while size < needed:
        size <<= 1
    transform = np.fft.rfft(indicator.astype(np.float64), size)
    convolution = np.fft.irfft(transform * transform, size)[:needed]
    rounded = np.rint(convolution).astype(np.int64)
    max_error = float(np.max(np.abs(convolution - rounded)))
    if max_error > 1e-5:
        raise RuntimeError(f"Error FFT excesivo: {max_error}")
    return rounded


def add_kernel_contribution(target: np.ndarray, q: np.ndarray, d: int, xmax: int) -> None:
    if d % 2 == 0:
        mmax = 2 * xmax // d
        m = np.arange(1, mmax + 1, dtype=np.int64)
        r_values = d * m // 2
        target[r_values] += q[m]
    else:
        kmax = xmax // d
        k = np.arange(1, kmax + 1, dtype=np.int64)
        r_values = d * k
        target[r_values] += q[2 * k]


def main() -> None:
    spf = spf_sieve(MAX_Y)
    kappa = inert_kernel_minus4(MAX_Y, spf)
    b = (kappa == 1).astype(np.int64)
    b[0] = 0
    convolution = fft_convolution_indicator(b)
    r = convolution[: MAX_Y + 1]
    diagonal = np.zeros(MAX_Y + 1, dtype=np.int64)
    diagonal[2::2] = b[1 : MAX_Y // 2 + 1]
    q = (r - diagonal) // 2

    # Comprobacion directa pequena.
    for n in range(2, 300):
        direct = sum(int(b[a] and b[n - a]) for a in range(1, n))
        if direct != int(r[n]):
            raise AssertionError((n, direct, int(r[n])))

    kernels = squarefree_inert_kernels(MAX_Y, spf)
    n_exact = np.zeros(MAX_X + 1, dtype=np.int64)
    truncated = {D: np.zeros(MAX_X + 1, dtype=np.int64) for D in TRUNCATIONS}
    for d in kernels:
        add_kernel_contribution(n_exact, q, d, MAX_X)
        for D in TRUNCATIONS:
            if d <= D:
                add_kernel_contribution(truncated[D], q, d, MAX_X)

    # Verificacion contra la definicion por igualdad de nucleos.
    for R in (100, 501, 2_000, 7_777, MAX_X):
        direct = int(np.count_nonzero(kappa[R - 1 : 0 : -1] == kappa[R + 1 : 2 * R]))
        if direct != int(n_exact[R]):
            raise AssertionError((R, direct, int(n_exact[R])))

    energy_cumulative = np.cumsum(r.astype(object) ** 2)
    rows: list[dict[str, object]] = []
    for X in CHECKS:
        indices = np.arange(2, X + 1, dtype=np.int64)
        values = n_exact[2 : X + 1].astype(np.float64)
        h = np.array([h_local_minus4(int(v), spf) for v in indices])
        mu = 0.75 * h * indices / np.log(indices)
        scale = math.log(X) ** 2 / X**3
        row: dict[str, object] = {
            "X": X,
            "energy_Y_eq_2X_scaled": float(energy_cumulative[2 * X] * math.log(2 * X) ** 2 / (2 * X) ** 3),
            "second_moment_scaled": float(np.dot(values, values) * scale),
            "mixed_with_H_scaled": float(np.dot(values, mu) * scale),
            "H_model_second_scaled": float(np.dot(mu, mu) * scale),
            "centered_second_scaled": float(np.dot(values - mu, values - mu) * scale),
            "first_moment_scaled": float(values.sum() * math.log(X) / X**2),
        }
        for D in TRUNCATIONS:
            diff = (n_exact[2 : X + 1] - truncated[D][2 : X + 1]).astype(np.float64)
            row[f"tail_L2_scaled_D_{D}"] = float(np.dot(diff, diff) * scale)
        rows.append(row)

    path = OUT / "segundo_momento_delta_m4.csv"
    with path.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)

    for row in rows:
        print(
            f"X={row['X']:6d}  M2={row['second_moment_scaled']:.8f}  "
            f"centrado={row['centered_second_scaled']:.8f}  "
            f"cola D=100={row['tail_L2_scaled_D_100']:.8f}"
        )


if __name__ == "__main__":
    main()
