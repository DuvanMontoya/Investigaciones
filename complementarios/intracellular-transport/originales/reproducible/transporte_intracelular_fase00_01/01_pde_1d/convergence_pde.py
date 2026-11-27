from pathlib import Path
import sys
import numpy as np
import matplotlib.pyplot as plt

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
sys.path.insert(0, str(HERE))

from diffusion_fv import solve_diffusion_fv, analytic_mean_for_uniform_last_cell

L = 10.0
D = 1.0
NX_VALUES = np.array([20, 30, 40, 60, 80])

num = []
exact_cell = []
mass_err = []

last = None
for nx in NX_VALUES:
    result = solve_diffusion_fv(
        L=L,
        D=D,
        nx=int(nx),
        cfl=0.20,
        t_max=400.0,
        survival_tol=1e-7,
    )
    last = result
    num.append(result.mean_fpt_from_survival)
    exact_cell.append(analytic_mean_for_uniform_last_cell(L, D, result.dx))
    mass_err.append(result.max_mass_error)

num = np.asarray(num)
exact_cell = np.asarray(exact_cell)
mass_err = np.asarray(mass_err)
target_continuum = L**2 / (2 * D)

fig = plt.figure(figsize=(8, 5))
ax = fig.add_subplot(111)
ax.plot(NX_VALUES, num, marker="o", label="MFPT desde EDP FV")
ax.plot(NX_VALUES, exact_cell, marker="s", linestyle="--",
        label="Exacto para masa uniforme en última celda")
ax.axhline(target_continuum, linestyle=":", label="L²/(2D)")
ax.set_xlabel("Número de volúmenes nx")
ax.set_ylabel("Tiempo medio [s]")
ax.set_title("Fase 01 — Convergencia espacial de la EDP")
ax.grid(True, alpha=0.25)
ax.legend()
fig.tight_layout()
out1 = ROOT / "figures" / "fase01_convergencia_pde.png"
fig.savefig(out1, dpi=180)

# Snapshots del último cálculo.
fig2 = plt.figure(figsize=(8, 5))
ax2 = fig2.add_subplot(111)
for t, c in sorted(last.snapshots.items()):
    ax2.plot(last.x, c, label=f"t={t:g} s")
ax2.set_xlabel("x [µm]")
ax2.set_ylabel("c(x,t) [1/µm]")
ax2.set_title("Fase 01 — Difusión hacia frontera absorbente")
ax2.grid(True, alpha=0.25)
ax2.legend()
fig2.tight_layout()
out2 = ROOT / "figures" / "fase01_snapshots.png"
fig2.savefig(out2, dpi=180)

print(f"Figura: {out1}")
print(f"Figura: {out2}")
print("\nnx   MFPT_num    MFPT_exact_cell    max_error_masa")
for nx, a, b, me in zip(NX_VALUES, num, exact_cell, mass_err):
    print(f"{nx:3d}  {a:10.5f}    {b:14.5f}    {me:.3e}")
