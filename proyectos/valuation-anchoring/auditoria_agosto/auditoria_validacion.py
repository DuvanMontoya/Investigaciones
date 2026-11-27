#!/usr/bin/env python3
"""Auditoría computacional reproducible de InvestigacionCompleta (1).tex.

Genera validaciones locales, contraejemplos exactos, revisión de tablas y
figuras diagnósticas. Requiere Python 3.11+, pandas, numpy y matplotlib.
"""
from __future__ import annotations

from math import exp, pi, sqrt
from pathlib import Path
import argparse

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

EULER_GAMMA = 0.5772156649015328606


def vp(n: int, p: int, cap: int = 10**9) -> int:
    if n == 0:
        return cap
    n = abs(n)
    k = 0
    while n % p == 0:
        n //= p
        k += 1
    return k


def legendre(a: int, p: int) -> int:
    a %= p
    if a == 0:
        return 0
    return 1 if pow(a, (p - 1) // 2, p) == 1 else -1


def unit_after_valuation(n: int, p: int, modulus: int) -> int | None:
    if n == 0:
        return None
    return (n // p ** vp(n, p)) % modulus


def odd_inert_finite(p: int, m: int, depth: int) -> tuple[float, float]:
    modulus = p**depth
    R = p**m
    failures = unresolved = 0
    for c in range(modulus):
        val = vp(R * R - c * c, p, cap=depth)
        if val >= depth:
            unresolved += 1
        elif val % 2:
            failures += 1
    return failures / modulus, unresolved / modulus


def two_inert_finite(m: int, depth: int) -> tuple[float, float]:
    modulus = 2**depth
    R = 2**m
    successes = unresolved = 0
    for c in range(modulus):
        val = vp(R * R - c * c, 2, cap=depth)
        if val >= depth:
            unresolved += 1
        elif val % 2 == 0:
            successes += 1
    return successes / modulus, unresolved / modulus


def special_finite(kind: str, m: int, depth: int) -> tuple[float, float]:
    p = 3 if kind == "ramified_p3" else 2
    modulus = p**depth
    R = p**m
    successes = zeros = 0
    for c in range(modulus):
        value = R * R - c * c
        if value == 0:
            zeros += 1
            continue
        if kind == "gauss":
            ok = unit_after_valuation(value, 2, 4) == 1
        elif kind == "minus8":
            ok = unit_after_valuation(value, 2, 8) in (1, 3)
        elif kind == "ramified_p3":
            ok = unit_after_valuation(value, 3, 3) == 1
        else:
            raise ValueError(f"Caso desconocido: {kind}")
        successes += int(ok)
    return successes / modulus, zeros / modulus


def ramified_formula(p: int, m: int) -> float:
    epsilon = legendre(-1, p)
    if epsilon == 1:
        return 1 - (p + 1) / (2 * p ** (m + 1))
    return (p + 1) / (2 * p ** (m + 1))


def ramified_finite(p: int, m: int, depth: int) -> tuple[float, float]:
    modulus = p**depth
    R = p**m
    successes = zeros = 0
    for c in range(modulus):
        value = R * R - c * c
        if value == 0:
            zeros += 1
            continue
        unit = unit_after_valuation(value, p, p)
        successes += int(unit is not None and legendre(unit, p) == 1)
    return successes / modulus, zeros / modulus


def count_odd_v3_up_to(x: int) -> int:
    total = 0
    power = 3
    sign = 1
    while power <= x:
        total += sign * (x // power)
        power *= 3
        sign *= -1
    return total


def haar_counterexample(n: int) -> dict[str, int | float]:
    R = 1 + 9 * (9**n - 1) // 8
    failures = count_odd_v3_up_to(2 * R - 1)
    predicted = (R - 1) / 2
    return {
        "n": n,
        "R_n": R,
        "fallos_discretos": failures,
        "prediccion_Haar": predicted,
        "discrepancia": failures - predicted,
        "valor_teorico_-n/2": -n / 2,
        "error_en_densidad": (failures - predicted) / (R - 1),
    }


def roots_of_unity(delta: int) -> int:
    return 6 if delta == -3 else 4 if delta == -4 else 2


def heegner_baseline(delta: int) -> float:
    return 4 * pi * exp(-EULER_GAMMA) / (
        roots_of_unity(delta) * sqrt(abs(delta))
    )


def build_local_table() -> pd.DataFrame:
    rows: list[dict] = []
    for p, depth in ((3, 9), (5, 7), (7, 6)):
        for m in (0, 1, 2):
            approx, unresolved = odd_inert_finite(p, m, depth)
            exact = 2 / (p**m * (p + 1))
            rows.append({
                "familia": "inerte impar: P(fallo)", "p": p, "m": m,
                "aproximacion_finita": approx, "formula_exacta": exact,
                "error_abs": abs(approx - exact),
                "masa_no_resuelta": unresolved,
            })
    for m in range(5):
        approx, unresolved = two_inert_finite(m, 18)
        exact = 1 - 1 / (3 * 2**m)
        rows.append({
            "familia": "2 inerte: P(exito)", "p": 2, "m": m,
            "aproximacion_finita": approx, "formula_exacta": exact,
            "error_abs": abs(approx - exact),
            "masa_no_resuelta": unresolved,
        })
    for kind, label, depth, formula in (
        ("gauss", "Delta=-4, p=2", 16, lambda m: 3 / 2 ** (m + 2)),
        ("minus8", "Delta=-8, p=2", 16,
         lambda m: 0.5 if m == 0 else 3 / 2 ** (m + 1)),
        ("ramified_p3", "Delta=-3, p=3 ramificado", 10,
         lambda m: 2 / 3 ** (m + 1)),
    ):
        for m in range(4):
            approx, unresolved = special_finite(kind, m, depth)
            exact = formula(m)
            rows.append({
                "familia": label, "p": 3 if kind == "ramified_p3" else 2,
                "m": m, "aproximacion_finita": approx,
                "formula_exacta": exact, "error_abs": abs(approx - exact),
                "masa_no_resuelta": unresolved,
            })
    return pd.DataFrame(rows)


def build_ramified_table() -> pd.DataFrame:
    rows = []
    for p, depth in ((3, 8), (5, 7), (7, 6), (11, 5), (13, 5)):
        for m in (0, 1, 2):
            approx, unresolved = ramified_finite(p, m, depth)
            exact = ramified_formula(p, m)
            rows.append({
                "p": p, "(-1/p)": legendre(-1, p), "m": m,
                "aproximacion_finita": approx, "formula_general": exact,
                "error_abs": abs(approx - exact), "masa_cero": unresolved,
            })
    return pd.DataFrame(rows)


def build_manuscript_table_check() -> pd.DataFrame:
    rows = [
        (-163, .276315, .156052, .000063, .000530, .004047, .564763, .004082),
        (-67, .430984, .241297, .000107, .000401, .006613, .559875, .006626),
        (-43, .537977, .303469, .000140, .001303, .022085, .564093, .022124),
        (-19, .809322, .473185, .000208, .001055, .017593, .584669, .017626),
        (-11, 1.063658, .650708, .000281, .001388, .022101, .611765, .022146),
        (-8, 1.247249, .692068, .000070, .001398, .019602, .554875, .019652),
        (-7, 1.333366, .431485, .000186, .000786, .011712, .323606, .011740),
        (-4, .881938, .735033, .000064, .001259, .019624, .833428, .019665),
        (-3, .678917, .566005, .000065, .001074, .016527, .833689, .016562),
    ]
    df = pd.DataFrame(rows, columns=[
        "Delta", "Cbase", "Cinf", "EE_WLS", "EE_sist", "Delta_modelo",
        "S_reportado", "EE_full_reportado",
    ])
    df["S_calculado"] = df.Cinf / df.Cbase
    df["error_S"] = df.S_calculado - df.S_reportado
    df["EE_full_calculado"] = np.sqrt(
        df.EE_WLS**2 + df.EE_sist**2 + df.Delta_modelo**2
    )
    df["error_EE_full"] = df.EE_full_calculado - df.EE_full_reportado
    df["Cbase_formula"] = [heegner_baseline(int(D)) for D in df.Delta]
    df["error_Cbase"] = df.Cbase_formula - df.Cbase
    return df


def build_ramified_reinterpretation() -> pd.DataFrame:
    reported = {
        -163: (.156052, .004082), -67: (.241297, .006626),
        -43: (.303469, .022124), -19: (.473185, .017626),
        -11: (.650708, .022146), -8: (.692068, .019652),
        -7: (.431485, .011740), -4: (.735033, .019665),
        -3: (.566005, .016562),
    }
    rows = []
    for delta, (c_unstar, ee_full) in reported.items():
        if delta in (-4, -8):
            mixture = 1.0
            c_star = c_unstar
        else:
            q = abs(delta)
            mixture = q / (q + 1)
            c_star = c_unstar / mixture
        if delta == -4:
            zeroth = .75
        elif delta == -8:
            zeroth = 1 / sqrt(2)
        else:
            q = abs(delta)
            w = 6 if delta == -3 else 2
            eta2 = 1 if delta % 8 == 1 else 2
            zeroth = 2 * eta2 * sqrt(q) / (w * (q - 1))
        rows.append({
            "Delta": delta, "C_inerte_only_reportado": c_unstar,
            "EE_full_reportado": ee_full, "factor_mezcla_q/(q+1)": mixture,
            "C_estrella_inferido": c_star,
            "prediccion_orden_cero_heuristica": zeroth,
            "diferencia": c_star - zeroth,
        })
    return pd.DataFrame(rows).sort_values("Delta")


def build_exact_power_families() -> pd.DataFrame:
    rows = []
    for m in range(1, 21):
        rows.append({"Delta": -4, "m": m, "R": 2**m, "N_exacto": 0})
        rows.append({"Delta": -8, "m": m, "R": 2**m, "N_exacto": 1})
    for q in (3, 7, 11, 19, 43, 67, 163):
        for m in range(1, 6):
            rows.append({"Delta": -q, "m": m, "R": q**m, "N_exacto": 0})
    return pd.DataFrame(rows)


def make_plots(out: Path, counter: pd.DataFrame) -> None:
    plt.figure(figsize=(8, 5))
    plt.plot(counter.n, counter.discrepancia, marker="o", label="discrepancia exacta")
    plt.plot(counter.n, counter["valor_teorico_-n/2"], linestyle="--", label="-n/2")
    plt.xlabel("n")
    plt.ylabel("fallos discretos - predicción Haar")
    plt.title("Contraejemplo: la discrepancia de conteo no permanece O(1)")
    plt.legend()
    plt.tight_layout()
    plt.savefig(out / "contraejemplo_lema_haar.png", dpi=180)
    plt.close()

    conv = []
    for depth in range(2, 11):
        approx, unresolved = odd_inert_finite(3, 0, depth)
        conv.append({"k": depth, "aproximacion": approx, "unresolved": unresolved})
    conv_df = pd.DataFrame(conv)
    plt.figure(figsize=(8, 5))
    plt.plot(conv_df.k, conv_df.aproximacion, marker="o", label="conteo módulo 3^k")
    plt.axhline(.5, linestyle="--", label="fórmula exacta 1/2")
    plt.xlabel("profundidad k")
    plt.ylabel("densidad")
    plt.title("Convergencia de la densidad local: p=3, m=0")
    plt.legend()
    plt.tight_layout()
    plt.savefig(out / "convergencia_densidad_local.png", dpi=180)
    plt.close()


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--out", type=Path, default=Path("."))
    args = parser.parse_args()
    out = args.out
    out.mkdir(parents=True, exist_ok=True)

    local = build_local_table()
    ramified = build_ramified_table()
    counter = pd.DataFrame([haar_counterexample(n) for n in range(1, 11)])
    manuscript = build_manuscript_table_check()
    reinterpretation = build_ramified_reinterpretation()
    powers = build_exact_power_families()

    local.to_csv(out / "resultados_validacion_computacional.csv", index=False)
    ramified.to_csv(out / "generalizacion_ramificada_impar.csv", index=False)
    counter.to_csv(out / "contraejemplo_discreto_haar.csv", index=False)
    manuscript.to_csv(out / "verificacion_tablas_manuscrito.csv", index=False)
    reinterpretation.to_csv(out / "relectura_constantes_ramificadas.csv", index=False)
    powers.to_csv(out / "familias_exactas_potencias_ramificadas.csv", index=False)
    make_plots(out, counter)

    text = [
        "AUDITORIA COMPUTACIONAL",
        "=" * 78,
        f"max error local: {local.error_abs.max():.12g}",
        f"max masa no resuelta: {local.masa_no_resuelta.max():.12g}",
        f"max error formula ramificada: {ramified.error_abs.max():.12g}",
        f"max error S tabla: {manuscript.error_S.abs().max():.12g}",
        f"max error EE_full tabla: {manuscript.error_EE_full.abs().max():.12g}",
        "",
        "CONTRAEJEMPLO DISCRETO-HAAR",
        counter.to_string(index=False),
        "",
        "RELECTURA RAMIFICADA",
        reinterpretation.to_string(index=False),
    ]
    (out / "salida_validacion_computacional.txt").write_text(
        "\n".join(text), encoding="utf-8"
    )
    print("\n".join(text[:8]))
    print(f"Archivos escritos en {out.resolve()}")


if __name__ == "__main__":
    main()
