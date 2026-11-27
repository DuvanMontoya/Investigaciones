"""
Fase 00 — Movimiento browniano y tiempo de primera llegada.

Modelo:
    dX_t = sqrt(2D) dW_t

Dominio:
    0 <= X_t <= L

Fronteras:
    x=0 absorbente
    x=L reflectante

Benchmark:
    E[T | X_0=L] = L^2/(2D)

La simulación incluye una corrección de Brownian bridge para reducir
el sesgo debido a observar la frontera absorbente solo en tiempos discretos.
"""

from __future__ import annotations

import math
import numpy as np


def analytic_mean_fpt(L: float, D: float, x0: float | None = None) -> float:
    """Tiempo medio exacto de primera llegada."""
    if L <= 0 or D <= 0:
        raise ValueError("L y D deben ser positivos.")
    if x0 is None:
        x0 = L
    if not 0 <= x0 <= L:
        raise ValueError("x0 debe pertenecer a [0,L].")
    return x0 * (2.0 * L - x0) / (2.0 * D)


def analytic_var_fpt_at_L(L: float, D: float) -> float:
    """
    Varianza exacta para X_0=L:
        Var(T) = L^4/(6 D^2)
    """
    return L**4 / (6.0 * D**2)


def _reflect_upper(y: np.ndarray, L: float) -> np.ndarray:
    """
    Reflexión robusta de sobrepasos en la frontera superior x=L.

    Con dt pequeño casi siempre basta una reflexión, pero el bucle evita
    errores patológicos si un incremento gaussiano es excepcionalmente grande.
    """
    y = y.copy()
    while np.any(y > L):
        mask = y > L
        y[mask] = 2.0 * L - y[mask]
    return y


def simulate_fpt(
    n_particles: int,
    L: float = 10.0,
    D: float = 1.0,
    dt: float = 0.02,
    seed: int | None = 12345,
    bridge_correction: bool = True,
    max_time: float = 5000.0,
) -> np.ndarray:
    """
    Simula tiempos de primera llegada de N partículas.

    La corrección Brownian-bridge usa, para endpoints positivos x,y,
        P(cruzar 0 durante dt | x,y) = exp(-x*y/(D*dt))
    en pasos que no reflejaron en L.

    Devuelve NaN para trayectorias censuradas por max_time.
    """
    if n_particles <= 0:
        raise ValueError("n_particles debe ser positivo.")
    if L <= 0 or D <= 0 or dt <= 0 or max_time <= 0:
        raise ValueError("L, D, dt y max_time deben ser positivos.")

    rng = np.random.default_rng(seed)
    x = np.full(n_particles, float(L), dtype=float)
    active = np.ones(n_particles, dtype=bool)
    arrivals = np.full(n_particles, np.nan, dtype=float)

    sigma = math.sqrt(2.0 * D * dt)
    n_steps_max = int(math.ceil(max_time / dt))

    for step in range(n_steps_max):
        if not np.any(active):
            break

        idx = np.flatnonzero(active)
        x_old = x[idx].copy()
        y_raw = x_old + sigma * rng.standard_normal(idx.size)

        reflected = y_raw > L
        y = _reflect_upper(y_raw, L)

        hit = y <= 0.0

        # Corrección de cruces no detectados entre dos tiempos discretos.
        if bridge_correction:
            candidates = (~hit) & (~reflected) & (x_old > 0.0) & (y > 0.0)
            if np.any(candidates):
                x_c = x_old[candidates]
                y_c = y[candidates]
                p_cross = np.exp(-(x_c * y_c) / (D * dt))
                crossed = rng.random(p_cross.size) < p_cross
                local = np.flatnonzero(candidates)
                hit[local[crossed]] = True

        if np.any(hit):
            hit_idx = idx[hit]
            # Resolución temporal de la llegada: O(dt).
            arrivals[hit_idx] = (step + 1) * dt
            active[hit_idx] = False

        survivors = ~hit
        x[idx[survivors]] = y[survivors]

    return arrivals


def summarize(arrivals: np.ndarray, L: float, D: float) -> dict:
    finite = np.isfinite(arrivals)
    n = arrivals.size
    n_hit = int(finite.sum())
    exact = analytic_mean_fpt(L, D)
    if n_hit == 0:
        return {
            "N": n,
            "captured": 0,
            "censored": n,
            "mean": math.nan,
            "stderr": math.nan,
            "exact": exact,
            "relative_error": math.nan,
        }

    vals = arrivals[finite]
    mean = float(vals.mean())
    stderr = float(vals.std(ddof=1) / math.sqrt(n_hit)) if n_hit > 1 else math.nan

    return {
        "N": n,
        "captured": n_hit,
        "censored": n - n_hit,
        "mean": mean,
        "stderr": stderr,
        "exact": exact,
        "relative_error": abs(mean - exact) / exact,
    }


if __name__ == "__main__":
    L, D, dt, N = 10.0, 1.0, 0.02, 10_000
    samples = simulate_fpt(N, L=L, D=D, dt=dt, seed=20260807)
    info = summarize(samples, L, D)

    print("Fase 00 — Browniano")
    for key, value in info.items():
        print(f"{key:>16}: {value}")
