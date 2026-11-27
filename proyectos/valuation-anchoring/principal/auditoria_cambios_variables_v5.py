#!/usr/bin/env python3
"""Comprobaciones exactas de los cambios triangulares y de núcleos.

Verifica por enumeración finita, sin reutilizar código de la Versión 4:
1. la biyección (R,c) <-> (u,v);
2. la parametrización d,e | 2R por l=[d,e], s=(l,2);
3. la integridad de alpha,beta y las identidades de argumentos;
4. casos d=e, d|e, coprimos y núcleos pares.
"""
from __future__ import annotations

import csv
import math
from pathlib import Path

OUT = Path(__file__).resolve().parent


def triangular_check(xmax: int) -> dict[str, object]:
    left = {(R, c) for R in range(2, xmax + 1) for c in range(1, R)}
    right = {
        (u, v)
        for u in range(1, 2 * xmax + 1)
        for v in range(u + 1, 2 * xmax + 1)
        if (u - v) % 2 == 0 and u + v <= 2 * xmax
    }
    mapped = {(R - c, R + c) for R, c in left}
    inverse_bad = 0
    for u, v in right:
        R = (u + v) // 2
        c = (v - u) // 2
        if (R, c) not in left or (R - c, R + c) != (u, v):
            inverse_bad += 1
    return {
        "test": "triangular_bijection",
        "X": xmax,
        "d": "",
        "e": "",
        "case_type": "",
        "lcm": "",
        "s": "",
        "alpha": "",
        "beta": "",
        "left_count": len(left),
        "right_count": len(right),
        "mismatches": len(mapped.symmetric_difference(right)) + inverse_bad,
    }


def case_type(d: int, e: int) -> str:
    if d == e:
        return "d=e"
    if d % e == 0 or e % d == 0:
        return "divisibility"
    if math.gcd(d, e) == 1:
        return "coprime"
    return "overlapping"


def divisibility_check(d: int, e: int, xmax: int) -> dict[str, object]:
    ell = math.lcm(d, e)
    s = math.gcd(ell, 2)
    alpha_num = 2 * ell
    beta_num = 2 * ell
    if alpha_num % (s * d) or beta_num % (s * e):
        raise AssertionError((d, e, "nonintegral alpha/beta"))
    alpha = alpha_num // (s * d)
    beta = beta_num // (s * e)

    left = [R for R in range(1, xmax + 1) if 2 * R % d == 0 and 2 * R % e == 0]
    right = [(ell // s) * m for m in range(1, s * xmax // ell + 1)]
    mismatches = int(left != right)
    for m, R in enumerate(right, start=1):
        if 2 * R // d != alpha * m or 2 * R // e != beta * m:
            mismatches += 1
    return {
        "test": "cross_kernel_parameterisation",
        "X": xmax,
        "d": d,
        "e": e,
        "case_type": case_type(d, e),
        "lcm": ell,
        "s": s,
        "alpha": alpha,
        "beta": beta,
        "left_count": len(left),
        "right_count": len(right),
        "mismatches": mismatches,
    }


def main() -> None:
    rows = [triangular_check(80)]
    pairs = [
        (1, 1),
        (1, 2),
        (2, 2),
        (1, 3),
        (3, 3),
        (3, 7),
        (2, 6),
        (3, 6),
        (6, 10),
        (6, 15),
        (10, 15),
    ]
    rows.extend(divisibility_check(d, e, 1000) for d, e in pairs)
    if any(int(row["mismatches"]) for row in rows):
        raise AssertionError("change-of-variables mismatch")

    path = OUT / "auditoria_cambios_variables_v5.csv"
    with path.open("w", newline="", encoding="utf-8") as fh:
        writer = csv.DictWriter(fh, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)
    print(f"cambios de variables: {len(rows)} pruebas, cero discrepancias")


if __name__ == "__main__":
    main()
