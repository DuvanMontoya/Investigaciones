#!/usr/bin/env python3
"""Enumeraciones independientes de densidades locales para la Versión 5.

Las enumeraciones se realizan sobre Z/p^k Z y con varias partes unitarias de R.
El caso n == 0 (mod p^k) se cuenta como éxito, de acuerdo con la convención
local que añade {0}; por ello las proporciones finitas convergen a la densidad
de Haar con un error de borde que desaparece al crecer k.

No se llama a ningún programa de la Versión 4.
"""
from __future__ import annotations

import csv
from fractions import Fraction
from pathlib import Path

OUT = Path(__file__).resolve().parent


def vp_capped(n: int, p: int, cap: int) -> tuple[int, int]:
    """Return (min(v_p(n), cap), signed unit part); n=0 gives (cap,0)."""
    if n == 0:
        return cap, 0
    v = 0
    while v < cap and n % p == 0:
        n //= p
        v += 1
    return v, n


def is_square_mod_p(u: int, p: int) -> bool:
    if u % p == 0:
        return True
    return pow(u % p, (p - 1) // 2, p) == 1


def local_success(kind: str, n: int, p: int, cap: int) -> bool:
    if n == 0:
        return True
    v, unit = vp_capped(n, p, cap)
    if kind in {"odd_inert", "two_inert"}:
        # If v reaches cap, the residue class lies in a shrinking boundary.
        return v == cap or v % 2 == 0
    if kind == "odd_ramified":
        return v == cap or is_square_mod_p(unit, p)
    if kind == "gaussian_2":
        return v == cap or unit % 4 == 1
    if kind == "minus8_2":
        return v == cap or unit % 8 in (1, 3)
    raise ValueError(kind)


def predicted(kind: str, p: int, m: int) -> Fraction:
    if kind == "odd_inert":
        return Fraction(1, 1) - Fraction(2, p**m * (p + 1))
    if kind == "two_inert":
        return Fraction(1, 1) - Fraction(1, 3 * 2**m)
    if kind == "odd_ramified":
        return Fraction(p + 1, 2 * p ** (m + 1))
    if kind == "gaussian_2":
        return Fraction(3, 2 ** (m + 2))
    if kind == "minus8_2":
        return Fraction(1, 2) if m == 0 else Fraction(3, 2 ** (m + 1))
    raise ValueError(kind)


def enumerate_density(kind: str, p: int, m: int, unit: int, k: int) -> tuple[int, int]:
    if unit % p == 0:
        raise ValueError("R_unit must be a p-adic unit")
    modulus = p**k
    R = p**m * unit
    success = 0
    for c in range(modulus):
        n = R * R - c * c
        if local_success(kind, n, p, k):
            success += 1
    return success, modulus


def odd_inert_h2_factor(p: int) -> Fraction:
    return Fraction(p**4 - p**3 + 4 * p**2 - p + 1, p**4 - p**3 - p + 1)


def mean_h_factor(kind: str, p: int) -> Fraction:
    if kind == "odd_inert":
        return Fraction(p * p + 1, p * p - 1)
    if kind == "two_inert":
        return Fraction(7, 6)
    if kind == "odd_ramified":
        return Fraction(p, p + 1)
    if kind == "gaussian_2":
        return Fraction(2, 3)
    if kind == "minus8_2":
        return Fraction(1, 1)
    raise ValueError(kind)


def mean_h2_factor(kind: str, p: int) -> Fraction:
    if kind == "odd_inert":
        return odd_inert_h2_factor(p)
    if kind == "two_inert":
        return Fraction(39, 28)
    if kind == "odd_ramified":
        return Fraction(p * p, p * p + p + 1)
    if kind == "gaussian_2":
        return Fraction(4, 7)
    if kind == "minus8_2":
        return Fraction(8, 7)
    raise ValueError(kind)


def main() -> None:
    density_rows: list[dict[str, object]] = []
    # (kind, p, m-values, unit-values, k-values)
    tests = [
        ("odd_inert", 3, (0, 1, 2), (1, 2), (5, 7, 9)),
        ("odd_inert", 5, (0, 1), (1, 2), (4, 6, 8)),
        ("two_inert", 2, (0, 1, 3), (1, 3, 5), (8, 10, 12, 14)),
        ("odd_ramified", 3, (0, 1, 2), (1, 2), (5, 7, 9)),
        ("odd_ramified", 7, (0, 1), (1, 3), (4, 6)),
        ("gaussian_2", 2, (0, 1, 3), (1, 3, 5), (8, 10, 12, 14)),
        ("minus8_2", 2, (0, 1, 2, 3), (1, 3, 5), (8, 10, 12, 14)),
    ]
    for kind, p, ms, units, ks in tests:
        for m in ms:
            for unit in units:
                for k in ks:
                    if k <= m + 2:
                        continue
                    success, total = enumerate_density(kind, p, m, unit, k)
                    observed = Fraction(success, total)
                    target = predicted(kind, p, m)
                    density_rows.append(
                        {
                            "kind": kind,
                            "p": p,
                            "m": m,
                            "R_unit": unit,
                            "k": k,
                            "success": success,
                            "total": total,
                            "observed_num": observed.numerator,
                            "observed_den": observed.denominator,
                            "predicted_num": target.numerator,
                            "predicted_den": target.denominator,
                            "absolute_error": f"{abs(float(observed - target)):.12g}",
                        }
                    )

    with (OUT / "auditoria_densidades_locales_v5.csv").open("w", newline="", encoding="utf-8") as fh:
        writer = csv.DictWriter(fh, fieldnames=list(density_rows[0]))
        writer.writeheader()
        writer.writerows(density_rows)

    constant_rows: list[dict[str, object]] = []
    for kind, primes in [
        ("odd_inert", (3, 5, 11)),
        ("two_inert", (2,)),
        ("odd_ramified", (3, 7, 11, 19, 43, 67, 163)),
        ("gaussian_2", (2,)),
        ("minus8_2", (2,)),
    ]:
        for p in primes:
            m1 = mean_h_factor(kind, p)
            m2 = mean_h2_factor(kind, p)
            constant_rows.append(
                {
                    "kind": kind,
                    "p": p,
                    "mean_H_factor_num": m1.numerator,
                    "mean_H_factor_den": m1.denominator,
                    "mean_H2_factor_num": m2.numerator,
                    "mean_H2_factor_den": m2.denominator,
                }
            )
    with (OUT / "auditoria_constantes_locales_v5.csv").open("w", newline="", encoding="utf-8") as fh:
        writer = csv.DictWriter(fh, fieldnames=list(constant_rows[0]))
        writer.writeheader()
        writer.writerows(constant_rows)

    finest: dict[tuple[str, int, int, int], float] = {}
    for row in density_rows:
        key = (str(row["kind"]), int(row["p"]), int(row["m"]), int(row["R_unit"]))
        err = float(row["absolute_error"])
        if key not in finest or int(row["k"]) > finest[key][0]:
            finest[key] = (int(row["k"]), err)  # type: ignore[assignment]
    max_finest = max(value[1] for value in finest.values())
    print(
        f"densidades: {len(density_rows)} filas; constantes: {len(constant_rows)} filas; "
        f"error máximo en nivel más fino={max_finest:.12g}"
    )


if __name__ == "__main__":
    main()
