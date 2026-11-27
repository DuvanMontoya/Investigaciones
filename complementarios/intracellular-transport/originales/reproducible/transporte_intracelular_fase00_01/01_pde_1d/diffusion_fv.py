"""
Fase 01 — Ecuación de difusión 1D por volúmenes finitos.

PDE:
    c_t = D c_xx

Forma conservativa:
    c_t + dJ/dx = 0,
    J = -D c_x

Fronteras:
    c(0,t) = 0          absorbente
    J(L,t) = 0          reflectante

La malla usa volúmenes de control con centros:
    x_i = (i+1/2) dx

Esto hace transparente la conservación:
    d/dt M_cito = -(flujo saliente)
y acumulamos ese flujo como M_capt.
"""

from __future__ import annotations

from dataclasses import dataclass
import numpy as np


@dataclass
class FVResult:
    x: np.ndarray
    c: np.ndarray
    t: float
    survival: float
    captured: float
    total_mass: float
    max_mass_error: float
    mean_fpt_from_survival: float
    dx: float
    dt: float
    steps: int
    snapshots: dict[float, np.ndarray]


def analytic_mean_fpt(L: float, D: float, x0: float) -> float:
    return x0 * (2.0 * L - x0) / (2.0 * D)


def analytic_mean_for_uniform_last_cell(L: float, D: float, dx: float) -> float:
    """
    Si la masa inicial está uniformemente distribuida en [L-dx, L],
    el MFPT exacto promedio es:
        L^2/(2D) - dx^2/(6D).
    """
    return L**2 / (2.0 * D) - dx**2 / (6.0 * D)


def solve_diffusion_fv(
    L: float = 10.0,
    D: float = 1.0,
    nx: int = 50,
    cfl: float = 0.20,
    t_max: float = 400.0,
    survival_tol: float = 1e-8,
    snapshot_times: tuple[float, ...] = (0.0, 5.0, 20.0, 50.0, 100.0),
) -> FVResult:
    if L <= 0 or D <= 0:
        raise ValueError("L y D deben ser positivos.")
    if nx < 4:
        raise ValueError("nx debe ser al menos 4.")
    if not (0 < cfl <= 0.25):
        raise ValueError(
            "Para este esquema explícito con frontera absorbente de media celda "
            "use cfl <= 0.25."
        )

    dx = L / nx
    dt = cfl * dx * dx / D
    x = (np.arange(nx) + 0.5) * dx

    # Masa inicial total = 1, uniforme en la última celda.
    c = np.zeros(nx, dtype=float)
    c[-1] = 1.0 / dx

    captured = 0.0
    t = 0.0
    survival = float(c.sum() * dx)
    mean_fpt = 0.0
    max_mass_error = 0.0
    steps = 0

    snapshots: dict[float, np.ndarray] = {}
    pending = sorted(float(s) for s in snapshot_times)

    def store_snapshots(current_t: float, current_c: np.ndarray):
        while pending and current_t + 0.5 * dt >= pending[0]:
            target = pending.pop(0)
            snapshots[target] = current_c.copy()

    store_snapshots(t, c)

    while t < t_max and survival > survival_tol:
        # J tiene nx+1 caras.
        J = np.zeros(nx + 1, dtype=float)

        # x=0 absorbente: c(0)=0. Distancia centro-frontera = dx/2.
        J[0] = -D * (c[0] - 0.0) / (dx / 2.0)

        # Caras interiores.
        J[1:nx] = -D * (c[1:] - c[:-1]) / dx

        # x=L reflectante: flujo nulo.
        J[nx] = 0.0

        c_new = c - (dt / dx) * (J[1:] - J[:-1])

        if c_new.min() < -1e-12:
            raise RuntimeError(
                f"Se produjo concentración negativa ({c_new.min():.3e}). "
                "Reduzca cfl."
            )

        # La cara izquierda tiene J<0 si sale masa hacia x<0.
        captured_new = captured + (-J[0]) * dt
        survival_new = float(c_new.sum() * dx)

        # E[T] = integral_0^inf S(t) dt.
        mean_fpt += 0.5 * (survival + survival_new) * dt

        total_mass = survival_new + captured_new
        max_mass_error = max(max_mass_error, abs(total_mass - 1.0))

        c = c_new
        captured = captured_new
        survival = survival_new
        t += dt
        steps += 1
        store_snapshots(t, c)

    return FVResult(
        x=x,
        c=c,
        t=t,
        survival=survival,
        captured=captured,
        total_mass=survival + captured,
        max_mass_error=max_mass_error,
        mean_fpt_from_survival=mean_fpt,
        dx=dx,
        dt=dt,
        steps=steps,
        snapshots=snapshots,
    )


if __name__ == "__main__":
    result = solve_diffusion_fv()
    exact = analytic_mean_for_uniform_last_cell(10.0, 1.0, result.dx)

    print("Fase 01 — Volúmenes finitos")
    print(f"dx                        = {result.dx:.6f}")
    print(f"dt                        = {result.dt:.6f}")
    print(f"pasos                     = {result.steps}")
    print(f"M_cito final              = {result.survival:.10f}")
    print(f"M_capt final              = {result.captured:.10f}")
    print(f"M_total final             = {result.total_mass:.10f}")
    print(f"max |M_total-1|           = {result.max_mass_error:.3e}")
    print(f"MFPT numérico             = {result.mean_fpt_from_survival:.6f} s")
    print(f"MFPT exacto (última celda)= {exact:.6f} s")
