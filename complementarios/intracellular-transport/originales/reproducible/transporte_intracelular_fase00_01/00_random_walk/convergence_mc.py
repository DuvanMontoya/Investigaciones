from pathlib import Path
import sys
import math
import numpy as np
import matplotlib.pyplot as plt

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
sys.path.insert(0, str(HERE))

from brownian_fpt import (
    simulate_fpt,
    analytic_mean_fpt,
    analytic_var_fpt_at_L,
)

L = 10.0
D = 1.0
DT = 0.02
N_MAX = 10_000
SEED = 20260807
N_VALUES = np.array([100, 300, 1000, 3000, 10_000])

samples = simulate_fpt(
    N_MAX,
    L=L,
    D=D,
    dt=DT,
    seed=SEED,
    bridge_correction=True,
)

if np.any(~np.isfinite(samples)):
    raise RuntimeError("Hay trayectorias censuradas; aumente max_time.")

exact = analytic_mean_fpt(L, D)
sigma_T = math.sqrt(analytic_var_fpt_at_L(L, D))

means = np.array([samples[:N].mean() for N in N_VALUES])
rel_err = np.abs(means - exact) / exact

# Banda estadística teórica del promedio (aprox. 95%).
halfwidth = 1.96 * sigma_T / np.sqrt(N_VALUES)

fig = plt.figure(figsize=(8, 5))
ax = fig.add_subplot(111)
ax.plot(N_VALUES, means, marker="o", label="Monte Carlo")
ax.axhline(exact, linestyle="--", label=f"Exacto = {exact:.3f} s")
ax.fill_between(
    N_VALUES,
    exact - halfwidth,
    exact + halfwidth,
    alpha=0.18,
    label="±1.96 σ/√N teórico",
)
ax.set_xscale("log")
ax.set_xlabel("Número de partículas N")
ax.set_ylabel("Tiempo medio de primera llegada [s]")
ax.set_title("Fase 00 — Convergencia Monte Carlo")
ax.grid(True, alpha=0.25)
ax.legend()
fig.tight_layout()

out = ROOT / "figures" / "fase00_convergencia_mc.png"
fig.savefig(out, dpi=180)
print(f"Figura: {out}")

print("\nN        T_MC [s]    error relativo")
for N, mean, err in zip(N_VALUES, means, rel_err):
    print(f"{N:6d}   {mean:10.4f}    {100*err:8.3f}%")

print(f"\nT_exact = {exact:.6f} s")
