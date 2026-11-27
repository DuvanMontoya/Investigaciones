#!/usr/bin/env python3
"""Verificación simbólica independiente de factores locales y nueve C_Delta.

Se usan sumas geométricas exactas de SymPy; los valores esperados se codifican
por separado y cada identidad se comprueba mediante simplificación simbólica.
"""
from __future__ import annotations

import csv
from pathlib import Path

import sympy as sp

OUT = Path(__file__).resolve().parent


def add_row(rows: list[dict[str, object]], category: str, name: str, derived: sp.Expr, expected: sp.Expr) -> None:
    derived = sp.factor(sp.simplify(derived))
    expected = sp.factor(sp.simplify(expected))
    verified = sp.simplify(derived - expected) == 0
    if not verified:
        raise AssertionError((category, name, derived, expected))
    rows.append(
        {
            "category": category,
            "name": name,
            "derived": sp.sstr(derived),
            "expected": sp.sstr(expected),
            "verified": verified,
            "decimal_if_numeric": "" if derived.free_symbols else f"{float(sp.N(derived, 18)):.12g}",
        }
    )


def main() -> None:
    rows: list[dict[str, object]] = []
    p = sp.symbols("p", positive=True, integer=True)
    m = sp.symbols("m", nonnegative=True, integer=True)

    A = (p + 1) / (p - 1)
    B = 2 / (p - 1)
    S1 = 1 / (p - 1)          # sum_{m>=1} p^{-m}
    S2 = 1 / (p**2 - 1)       # sum_{m>=1} p^{-2m}
    S3 = 1 / (p**3 - 1)       # sum_{m>=1} p^{-3m}
    m1_inert = (1 - 1 / p) * (1 + A * S1 - B * S2)
    m2_inert = (1 - 1 / p) * (1 + A**2 * S1 - 2 * A * B * S2 + B**2 * S3)
    add_row(rows, "local_mean", "odd_inert_M1", m1_inert, (p**2 + 1) / (p**2 - 1))
    add_row(
        rows,
        "local_mean_square",
        "odd_inert_M2",
        m2_inert,
        (p**4 - p**3 + 4 * p**2 - p + 1) / (p**4 - p**3 - p + 1),
    )

    m1_ram = (1 - 1 / p) / (1 - p**-2)
    m2_ram = (1 - 1 / p) / (1 - p**-3)
    add_row(rows, "local_mean", "odd_ramified_M1", m1_ram, p / (p + 1))
    add_row(rows, "local_mean_square", "odd_ramified_M2", m2_ram, p**2 / (p**2 + p + 1))

    two_m1 = sp.Rational(1, 2) * (sp.Rational(3, 2) * 2 - sp.Rational(1, 2) * sp.Rational(4, 3))
    two_m2 = sp.Rational(1, 2) * (
        sp.Rational(9, 4) * 2
        - sp.Rational(3, 2) * sp.Rational(4, 3)
        + sp.Rational(1, 4) * sp.Rational(8, 7)
    )
    add_row(rows, "local_mean", "two_inert_M1", two_m1, sp.Rational(7, 6))
    add_row(rows, "local_mean_square", "two_inert_M2", two_m2, sp.Rational(39, 28))

    gauss_m1 = sp.Rational(1, 2) / (1 - sp.Rational(1, 4))
    gauss_m2 = sp.Rational(1, 2) / (1 - sp.Rational(1, 8))
    add_row(rows, "local_mean", "gaussian_M1", gauss_m1, sp.Rational(2, 3))
    add_row(rows, "local_mean_square", "gaussian_M2", gauss_m2, sp.Rational(4, 7))

    minus8_m1 = sp.Rational(1, 2) * (1 + 3 * sp.Rational(1, 3))
    minus8_m2 = sp.Rational(1, 2) * (1 + 9 * sp.Rational(1, 7))
    add_row(rows, "local_mean", "minus8_M1", minus8_m1, sp.Integer(1))
    add_row(rows, "local_mean_square", "minus8_M2", minus8_m2, sp.Rational(8, 7))

    add_row(
        rows,
        "cancellation",
        "odd_inert_factor_cancellation",
        (1 - p**-2) ** -1 * (1 + p**-2) / ((p**2 + 1) / (p**2 - 1)),
        sp.Integer(1),
    )
    add_row(
        rows,
        "cancellation",
        "odd_ramified_factor_ratio",
        (1 - 1 / p) ** -1 / (p / (p + 1)),
        (p + 1) / (p - 1),
    )

    sqrt = sp.sqrt
    expected = {
        -3: sp.Rational(4, 3) / sqrt(3),
        -4: sp.Rational(3, 4),
        -7: sp.Rational(4, 3) / sqrt(7),
        -8: 1 / sqrt(2),
        -11: sp.Rational(12, 5) / sqrt(11),
        -19: sp.Rational(20, 9) / sqrt(19),
        -43: sp.Rational(44, 21) / sqrt(43),
        -67: sp.Rational(68, 33) / sqrt(67),
        -163: sp.Rational(164, 81) / sqrt(163),
    }
    data = {
        -3: (6, 2, 3),
        -4: (4, 3, None),
        -7: (2, 1, 7),
        -8: (2, 2, None),
        -11: (2, 2, 11),
        -19: (2, 2, 19),
        -43: (2, 2, 43),
        -67: (2, 2, 67),
        -163: (2, 2, 163),
    }
    for delta, (w, tau, ramified) in data.items():
        derived = sp.Rational(2 * tau, w) / sqrt(abs(delta))
        if ramified is not None:
            derived *= sp.Rational(ramified + 1, ramified - 1)
        add_row(rows, "class_one_constant", f"C_Delta_{delta}", derived, expected[delta])

    path = OUT / "auditoria_constantes_simbolica_v5.csv"
    with path.open("w", newline="", encoding="utf-8") as fh:
        writer = csv.DictWriter(fh, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)
    print(f"constantes simbólicas: {len(rows)} identidades verificadas")


if __name__ == "__main__":
    main()
