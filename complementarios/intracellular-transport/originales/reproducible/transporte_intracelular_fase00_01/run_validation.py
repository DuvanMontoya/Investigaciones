from pathlib import Path
import sys
import math
import numpy as np

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "00_random_walk"))
sys.path.insert(0, str(ROOT / "01_pde_1d"))

from brownian_fpt import simulate_fpt, analytic_mean_fpt, summarize
from diffusion_fv import solve_diffusion_fv, analytic_mean_for_uniform_last_cell


def main():
    L = 10.0
    D = 1.0

    print("=" * 72)
    print("FASE 00 — MICRO: MOVIMIENTO BROWNIANO")
    print("=" * 72)
    arrivals = simulate_fpt(
        10_000,
        L=L,
        D=D,
        dt=0.02,
        seed=20260807,
        bridge_correction=True,
    )
    info = summarize(arrivals, L, D)
    for k, v in info.items():
        print(f"{k:>18}: {v}")

    if info["censored"] != 0:
        raise AssertionError("Hay trayectorias censuradas.")
    if info["relative_error"] > 0.05:
        raise AssertionError("Monte Carlo no alcanzó tolerancia del 5%.")

    print("\n" + "=" * 72)
    print("FASE 01 — MACRO: EDP POR VOLÚMENES FINITOS")
    print("=" * 72)
    pde = solve_diffusion_fv(
        L=L,
        D=D,
        nx=60,
        cfl=0.20,
        t_max=400.0,
        survival_tol=1e-7,
    )
    exact_cell = analytic_mean_for_uniform_last_cell(L, D, pde.dx)
    rel = abs(pde.mean_fpt_from_survival - exact_cell) / exact_cell

    print(f"dx                   : {pde.dx:.8f}")
    print(f"dt                   : {pde.dt:.8f}")
    print(f"M_cito               : {pde.survival:.12f}")
    print(f"M_capt               : {pde.captured:.12f}")
    print(f"M_total              : {pde.total_mass:.12f}")
    print(f"max error masa       : {pde.max_mass_error:.3e}")
    print(f"MFPT numérico        : {pde.mean_fpt_from_survival:.8f}")
    print(f"MFPT exacto celda    : {exact_cell:.8f}")
    print(f"error relativo MFPT  : {100*rel:.5f}%")

    if pde.max_mass_error > 1e-10:
        raise AssertionError("Falló conservación de masa.")
    if rel > 0.01:
        raise AssertionError("MFPT PDE no alcanzó tolerancia del 1%.")

    print("\nVALIDACIÓN FASE 00–01: OK")


if __name__ == "__main__":
    main()
