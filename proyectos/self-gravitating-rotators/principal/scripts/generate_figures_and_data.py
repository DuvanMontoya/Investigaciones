#!/usr/bin/env python3
"""
Generacion reproducible de datos y figuras para el manuscrito RABC corregido.
El script recalcula q, compacticidades ecuatorial y volumetrica,
integra modelos politropicos esfericos de Lane-Emden como referencia de escala,
verifica la condicion integral de Jacobi homogeneo para Haumea,
y genera un atlas fenomenologico etiquetado explicitamente como prototipo.
"""
from __future__ import annotations

import math
from pathlib import Path
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch
from matplotlib.colors import ListedColormap, BoundaryNorm
from scipy.integrate import solve_ivp, simpson, quad

ROOT = Path(__file__).resolve().parents[1]
FIG = ROOT / "figures"
DATA = ROOT / "data"
FIG.mkdir(exist_ok=True)
DATA.mkdir(exist_ok=True)

G = 6.67430e-11
c = 299_792_458.0
DAY = 86_400.0
HOUR = 3_600.0

# Datos fisicos usados para reproducibilidad. Los planetas se basan en tablas
# JPL/NASA. La fila principal de Haumea usa una convencion de catalogo
# (Re=870 km, RV=715 km) y se complementa con una tabla separada de
# convenciones derivadas de los ejes de ocultacion.
BODIES = [
    # name, class, mass kg, equatorial radius km, volume/mean radius km, rotation period hours
    ("Mercurio", "rocoso", 3.30103e23, 2440.53, 2439.40, 58.6462 * 24),
    ("Venus", "rocoso", 4.86731e24, 6051.80, 6051.80, 243.0185 * 24),
    ("Tierra", "rocoso", 5.97217e24, 6378.1366, 6371.0084, 23.9344696),
    ("Marte", "rocoso", 6.41691e23, 3396.19, 3389.50, 24.6229),
    ("Jupiter", "gigante", 1.898125e27, 71492.0, 69911.0, 9.9250),
    ("Saturno", "gigante", 5.68317e26, 60268.0, 58232.0, 10.656),
    ("Urano", "gigante helado", 8.68099e25, 25559.0, 25362.0, 17.24),
    ("Neptuno", "gigante helado", 1.02409e26, 24764.0, 24622.0, 16.11),
    ("Haumea", "enano rapido", 4.006e21, 870.0, 715.0, 3.9155),
    ("Sol", "estrella", 1.9885e30, 695700.0, 695700.0, 25.05 * 24),
]


def compute_observational_table() -> pd.DataFrame:
    rows = []
    for name, cls, M, Re_km, RV_km, P_hr in BODIES:
        Re = Re_km * 1000.0
        RV = RV_km * 1000.0
        omega = 2.0 * math.pi / (abs(P_hr) * HOUR)
        q = omega**2 * Re**3 / (G * M)
        C_e = G * M / (Re * c**2)
        C_V = G * M / (RV * c**2)
        rows.append(
            dict(
                cuerpo=name,
                clase=cls,
                masa_kg=M,
                R_e_km=Re_km,
                R_V_km=RV_km,
                P_rot_h=P_hr,
                q=q,
                C_e=C_e,
                C_V=C_V,
                C_ratio=C_V / C_e,
            )
        )
    df = pd.DataFrame(rows)
    df.to_csv(DATA / "observational_rotators_corrected.csv", index=False)
    return df


def lane_emden_constants(n: float) -> tuple[float, float, float, float, float]:
    """Return xi1, theta'(xi1), k=I/MR^2, alpha=|W|R/GM^2, beta/(q/3)."""
    if abs(n) < 1e-14:
        xi1 = math.sqrt(6.0)
        theta_prime = -xi1 / 3.0
        k = 0.4
        alpha = 3.0 / (5.0 - n)
        return xi1, theta_prime, k, alpha, 3.0 * k / (2.0 * alpha)

    eps = 1e-6

    def rhs(x, y):
        theta, phi = y
        theta_n = max(theta, 0.0) ** n
        return [phi, -2.0 * phi / x - theta_n]

    y0 = [1.0 - eps**2 / 6.0 + n * eps**4 / 120.0, -eps / 3.0 + n * eps**3 / 30.0]

    def hit_surface(x, y):
        return y[0]

    hit_surface.terminal = True
    hit_surface.direction = -1
    sol = solve_ivp(
        rhs,
        (eps, 100.0),
        y0,
        events=hit_surface,
        dense_output=True,
        rtol=1e-10,
        atol=1e-12,
        max_step=0.01,
    )
    xi1 = float(sol.t_events[0][0])
    theta_prime = float(sol.sol(xi1)[1])
    xs = np.linspace(eps, xi1, 20000)
    theta = np.maximum(sol.sol(xs)[0], 0.0)
    integral = simpson(theta**n * xs**4, x=xs)
    k = (2.0 / 3.0) * integral / (-xi1**4 * theta_prime)
    alpha = 3.0 / (5.0 - n)
    ratio = 3.0 * k / (2.0 * alpha)
    return xi1, theta_prime, k, alpha, ratio



def compute_haumea_radius_conventions() -> pd.DataFrame:
    """Compare q for distinct radius conventions for Haumea.

    The occultation axes are 2322 x 1704 x 1026 km (full axes), hence
    semiaxes a=1161 km, b=852 km, c=513 km.  The point is not to declare
    one radius as the absolute truth, but to make the convention explicit.
    """
    M = 4.006e21
    P_hr = 3.9155
    omega = 2.0 * math.pi / (P_hr * HOUR)
    a, b, caxis = 1161.0, 852.0, 513.0
    choices = [
        ("catalog_equatorial_radius", 870.0),
        ("occultation_sqrt_ab", math.sqrt(a*b)),
        ("occultation_mean_ab", 0.5*(a+b)),
        ("occultation_semimajor_a", a),
        ("occultation_volume_radius", (a*b*caxis)**(1/3)),
    ]
    rows = []
    for label, R_km in choices:
        R = R_km * 1000.0
        rows.append(dict(
            convention=label,
            radius_km=R_km,
            q=omega**2 * R**3 / (G*M),
            compactness=G*M/(R*c**2),
        ))
    df = pd.DataFrame(rows)
    df.to_csv(DATA / "haumea_radius_conventions.csv", index=False)
    return df

def compute_polytrope_table() -> pd.DataFrame:
    ns = [0.0, 0.5, 1.0, 1.5, 3.0]
    rows = []
    for n in ns:
        xi1, ph, k, alpha, ratio = lane_emden_constants(n)
        rows.append(dict(n=n, xi1=xi1, theta_prime_surface=ph, k=k, alpha=alpha, beta_over_q_over_3=ratio, beta_over_q=k/(2*alpha)))
    df = pd.DataFrame(rows)
    df.to_csv(DATA / "polytrope_beta_correction.csv", index=False)
    return df



def ellipsoid_A_coeffs(a: float, b: float, c_axis: float) -> tuple[float, float, float]:
    """Dimensionless Chandrasekhar A_i coefficients, sum A_i=2."""
    abc = a * b * c_axis
    axes = [a, b, c_axis]
    vals = []
    for ai in axes:
        def integrand(u):
            delta = math.sqrt((a*a + u) * (b*b + u) * (c_axis*c_axis + u))
            return abc / ((ai*ai + u) * delta)
        val, _ = quad(integrand, 0.0, math.inf, epsabs=1e-12, epsrel=1e-12, limit=200)
        vals.append(val)
    return tuple(vals)


def compute_haumea_jacobi_check() -> pd.DataFrame:
    """Check exact homogeneous Jacobi ellipsoid condition for observed Haumea axes."""
    a = 1.0
    b = 1704.0 / 2322.0
    cax = 1026.0 / 2322.0
    A1, A2, A3 = ellipsoid_A_coeffs(a, b, cax)
    Qa = A1 - A3 * (cax / a) ** 2
    Qb = A2 - A3 * (cax / b) ** 2
    symmetric_residual = abs(Qb - Qa) / ((abs(Qa) + abs(Qb)) / 2.0)
    eta = (a / b - 1.0) / (1.0 - cax / a)
    df = pd.DataFrame([dict(
        b_over_a=b,
        c_over_a=cax,
        A1=A1,
        A2=A2,
        A3=A3,
        A_sum=A1 + A2 + A3,
        Qa=Qa,
        Qb=Qb,
        symmetric_residual=symmetric_residual,
        eta_H=eta,
    )])
    df.to_csv(DATA / "haumea_jacobi_check.csv", index=False)
    return df

def smoothstep(s, a, b):
    t = np.clip((s - a) / (b - a), 0.0, 1.0)
    return t * t * (3.0 - 2.0 * t)


def sigmoid(x):
    return 1.0 / (1.0 + np.exp(-x))


def synthetic_event_scores(n, s):
    """Scores de llegada tau_i in [0,1]. Son marcadores fenomenologicos, no beta fisico."""
    nc = 0.808 + 0.75 * s**1.2
    raw_Jsec = -1.00 + 0.80 * (n / nc) ** 2 + 0.20 * s
    raw_K = raw_Jsec - 1.00 * (n - nc)
    raw_corot = 1.50 - 2.20 * smoothstep(s, 0.45, 0.95) + 0.12 * (n - 1.80) ** 2
    raw_tor = 1.45 - 2.30 * smoothstep(s, 0.68, 0.98) + 0.12 * (n - 1.20) ** 2
    raw_frag = 1.70 - 2.00 * smoothstep(s, 0.60, 0.98) - 0.10 * n * smoothstep(s, 0.60, 0.98)
    return np.stack([sigmoid(raw_Jsec), sigmoid(raw_K), sigmoid(raw_corot), sigmoid(raw_tor), sigmoid(raw_frag)], axis=0)

EVENT_NAMES = np.array(["Jsec", "K", "corot", "tor", "frag"])
EVENT_TEX = [r"$E_J^{\rm sec}$", r"$E_K$", r"$E_{\rm corot}$", r"$E_{\rm tor}$", r"$E_{\rm frag}$"]
EVENT_COLORS = ["#4C72B0", "#DD8452", "#55A868", "#8172B3", "#C44E52"]


def compute_event_grid():
    n_grid = np.linspace(0.0, 3.0, 401)
    s_grid = np.linspace(0.0, 0.98, 321)
    N, S = np.meshgrid(n_grid, s_grid)
    scores = synthetic_event_scores(N, S)
    winner = np.argmin(scores, axis=0)
    ordered = np.sort(scores, axis=0)
    margin = ordered[1] - ordered[0]
    counts = pd.Series(winner.ravel()).value_counts().sort_index()
    summary = pd.DataFrame({"evento": EVENT_NAMES[counts.index], "celdas": counts.values})
    summary.to_csv(DATA / "phenomenological_event_counts.csv", index=False)
    np.savez(DATA / "phenomenological_grid.npz", n=n_grid, s=s_grid, winner=winner, margin=margin, scores=scores)
    return n_grid, s_grid, N, S, scores, winner, margin, summary


def savefig(name):
    plt.tight_layout()
    plt.savefig(FIG / name, dpi=220, bbox_inches="tight")
    plt.savefig(FIG / name.replace(".png", ".pdf"), bbox_inches="tight")
    plt.close()


def fig_hierarchy():
    plt.figure(figsize=(11.2, 5.8))
    ax = plt.gca()
    ax.set_axis_off()
    nodes = [
        ("Esfera\nlimite no rotante", 0.08, 0.58),
        ("Maclaurin\noblato", 0.27, 0.58),
        ("Jacobi-like\ntriaxial", 0.47, 0.75),
        ("Kepler\ncúspide", 0.47, 0.40),
        ("Núcleo-disco\n/ sinestia", 0.69, 0.68),
        ("Toroide\nrotación diferencial", 0.69, 0.32),
        ("Fragmentación\n/ contacto", 0.89, 0.50),
    ]
    for text, x, y in nodes:
        box = FancyBboxPatch((x-0.075, y-0.075), 0.15, 0.15,
                             boxstyle="round,pad=0.018,rounding_size=0.02",
                             linewidth=1.3, edgecolor="0.25", facecolor="0.95")
        ax.add_patch(box)
        ax.text(x, y, text, ha="center", va="center", fontsize=10)
    arrows = [(0.155,0.58,0.195,0.58),(0.345,0.61,0.395,0.72),(0.345,0.55,0.395,0.43),
              (0.545,0.75,0.615,0.68),(0.545,0.40,0.615,0.33),(0.765,0.68,0.815,0.52),(0.765,0.32,0.815,0.47)]
    for x1,y1,x2,y2 in arrows:
        ax.add_patch(FancyArrowPatch((x1,y1),(x2,y2),arrowstyle="-|>",mutation_scale=12,linewidth=1.2,color="0.25"))
    ax.text(0.5, 0.08, r"La secuencia no es evolución universal: es un mapa de rutas morfológicas cuando cambian $q,\,\beta,\,n,\,s,\,\Theta$.",
            ha="center", fontsize=10)
    savefig("fig01_hierarchy.png")


def fig_q_bar(df):
    d = df.sort_values("q")
    plt.figure(figsize=(10.5, 6.0))
    plt.barh(d["cuerpo"], d["q"], color="0.50")
    plt.xscale("log")
    plt.xlabel(r"$q=\omega^2R_e^3/(GM)$")
    plt.title("Rotacion local: aceleracion centrifuga ecuatorial frente a gravedad")
    plt.text(d["q"].min()*1.15, -0.8, "No se superponen umbrales de beta: q es local y beta requiere estructura interna.", fontsize=9)
    savefig("fig02_q_bar.png")


def fig_q_vs_C(df):
    plt.figure(figsize=(9.5, 6.5))
    for cls, sub in df.groupby("clase"):
        plt.scatter(sub["C_e"], sub["q"], s=68, label=cls)
        for _, r in sub.iterrows():
            plt.text(r["C_e"]*1.08, r["q"]*1.04, r["cuerpo"], fontsize=8)
    plt.xscale("log"); plt.yscale("log")
    plt.xlabel(r"$C_e=GM/(R_e c^2)$")
    plt.ylabel(r"$q$")
    plt.title(r"Anclas observacionales en el plano $q$--$C_e$")
    plt.legend(loc="lower right", fontsize=8)
    plt.grid(True, which="both", alpha=0.25)
    savefig("fig03_q_vs_C.png")


def fig_polytrope_correction(poly):
    # Smooth curve sampled by Lane-Emden; avoid n=5 singularity.
    ns = np.linspace(0, 3.2, 45)
    ratios = []
    for n in ns:
        ratios.append(lane_emden_constants(float(n))[4])
    plt.figure(figsize=(9.0, 5.8))
    plt.plot(ns, ratios, linewidth=2.0)
    plt.scatter(poly["n"], poly["beta_over_q_over_3"], s=52, zorder=3)
    for _, r in poly.iterrows():
        plt.text(r["n"]+0.035, r["beta_over_q_over_3"]+0.012, f"n={r['n']:.1f}", fontsize=8)
    plt.axhline(1.0, linestyle="--", color="0.4", linewidth=1)
    plt.xlabel(r"Indice politropico $n$")
    plt.ylabel(r"$\beta /(q/3)$")
    plt.title("Por que $q/3$ solo es exacto para una esfera homogenea")
    plt.grid(True, alpha=0.25)
    savefig("fig04_polytrope_beta_correction.png")


def fig_threshold_race():
    n = np.linspace(0.0, 2.3, 500)
    plt.figure(figsize=(9.6, 6.0))
    for s, ls in [(0.0, "-"), (0.35, "--"), (0.65, ":")]:
        scores = synthetic_event_scores(n, s*np.ones_like(n))
        plt.plot(n, scores[0], ls=ls, linewidth=2.0, label=rf"$E_J^{{\rm sec}}$, $s={s:.2f}$")
        plt.plot(n, scores[1], ls=ls, linewidth=2.0, label=rf"$E_K$, $s={s:.2f}$")
        nc = 0.808 + 0.75*s**1.2
        plt.axvline(nc, color="0.75", linewidth=0.7)
    plt.xlabel(r"Indice politropico $n$")
    plt.ylabel(r"score de llegada sintetico $\widehat\tau_i$")
    plt.title("Carrera fenomenologica Jacobi--Kepler: igualdad en $n_c(s)$")
    plt.legend(ncol=2, fontsize=8)
    plt.grid(True, alpha=0.25)
    savefig("fig05_threshold_race.png")


def fig_phase_and_margin(n_grid, s_grid, winner, margin):
    cmap = ListedColormap(EVENT_COLORS)
    norm = BoundaryNorm(np.arange(-0.5, len(EVENT_NAMES)+0.5, 1), cmap.N)
    plt.figure(figsize=(10.5, 6.2))
    plt.imshow(winner, origin="lower", aspect="auto", extent=[n_grid.min(), n_grid.max(), s_grid.min(), s_grid.max()], cmap=cmap, norm=norm)
    cbar = plt.colorbar(ticks=np.arange(len(EVENT_NAMES)))
    cbar.ax.set_yticklabels(EVENT_TEX)
    plt.axvline(0.808, color="white", linestyle="--", linewidth=1.2)
    plt.text(0.825, 0.02, r"$n=0.808$", color="white", fontsize=9)
    plt.xlabel(r"Indice politropico $n$")
    plt.ylabel(r"Cizalla diferencial $s=1-\Omega_e/\Omega_c$")
    plt.title(r"Atlas fenomenologico: primer evento $E_1(n,s)$")
    savefig("fig06_phase_ns_E1.png")

    plt.figure(figsize=(10.5, 6.2))
    im = plt.imshow(margin, origin="lower", aspect="auto", extent=[n_grid.min(), n_grid.max(), s_grid.min(), s_grid.max()], cmap="viridis")
    plt.colorbar(im, label=r"$\Delta\widehat\tau=\widehat\tau_2-\widehat\tau_1$")
    plt.contour(n_grid, s_grid, margin, levels=[0.01, 0.02, 0.04], colors="white", linewidths=0.8)
    plt.xlabel(r"Indice politropico $n$")
    plt.ylabel(r"Cizalla diferencial $s$")
    plt.title("Margen entre los dos eventos mas tempranos")
    savefig("fig07_tie_margin.png")


def fig_discrete_table():
    ns = np.array([0.0, 0.4, 0.808, 1.2, 1.6, 2.0, 2.5, 3.0])
    ss = np.array([0.0, 0.15, 0.30, 0.45, 0.60, 0.75, 0.90, 0.98])
    N, S = np.meshgrid(ns, ss)
    winner = np.argmin(synthetic_event_scores(N, S), axis=0)
    cmap = ListedColormap(EVENT_COLORS)
    norm = BoundaryNorm(np.arange(-0.5, len(EVENT_NAMES)+0.5, 1), cmap.N)
    plt.figure(figsize=(10.5, 5.7))
    plt.imshow(winner, cmap=cmap, norm=norm, aspect="auto")
    plt.xticks(range(len(ns)), [f"{x:.3g}" for x in ns])
    plt.yticks(range(len(ss)), [f"{x:.2f}" for x in ss])
    for i in range(len(ss)):
        for j in range(len(ns)):
            plt.text(j, i, EVENT_NAMES[winner[i,j]], ha="center", va="center", fontsize=8, color="white")
    plt.xlabel(r"$n$")
    plt.ylabel(r"$s$")
    plt.title("Muestreo discreto del atlas fenomenologico")
    savefig("fig08_colored_table_ns.png")


def fig_scf_flowchart():
    plt.figure(figsize=(11.2, 4.7))
    ax = plt.gca(); ax.set_axis_off()
    steps = [
        "Elegir\n$(n,s,\\Theta,C)$",
        "Resolver\nEuler-Poisson/SCF",
        "Construir rama\n$X(\\tau)$",
        "Analisis lineal\nmodos $m$",
        "Detectar\n$\\tau_i$",
        "Clasificar\n$E_1$",
    ]
    xs = np.linspace(0.08, 0.92, len(steps))
    y = 0.55
    for idx, (x, text) in enumerate(zip(xs, steps)):
        box = FancyBboxPatch((x-0.065,y-0.105),0.13,0.21,boxstyle="round,pad=0.02",fc="0.95",ec="0.25",lw=1.2)
        ax.add_patch(box)
        ax.text(x,y,text,ha="center",va="center",fontsize=10)
        if idx < len(steps)-1:
            ax.add_patch(FancyArrowPatch((x+0.07,y),(xs[idx+1]-0.07,y),arrowstyle="-|>",mutation_scale=13,lw=1.2,color="0.25"))
    ax.text(0.5,0.16,"El atlas del manuscrito es una prueba de concepto. La publicacion fisica exige reemplazar cada score por umbrales SCF y autovalores reales.",ha="center",fontsize=10)
    savefig("fig09_scf_pipeline.png")


def main():
    df = compute_observational_table()
    poly = compute_polytrope_table()
    haumea = compute_haumea_jacobi_check()
    haumea_radii = compute_haumea_radius_conventions()
    n_grid, s_grid, N, S, scores, winner, margin, summary = compute_event_grid()
    fig_hierarchy()
    fig_q_bar(df)
    fig_q_vs_C(df)
    fig_polytrope_correction(poly)
    fig_threshold_race()
    fig_phase_and_margin(n_grid, s_grid, winner, margin)
    fig_discrete_table()
    fig_scf_flowchart()
    print("Tablas generadas:")
    print(df[["cuerpo", "q", "C_e", "C_V"]].to_string(index=False))
    print("\nCorreccion politropica:")
    print(poly[["n", "k", "alpha", "beta_over_q_over_3"]].to_string(index=False))
    print("\nChequeo Jacobi homogeneo de Haumea:")
    print(haumea.to_string(index=False))
    print("\nConvenciones de radio para Haumea:")
    print(haumea_radii.to_string(index=False))
    print("\nConteo de eventos fenomenologicos:")
    print(summary.to_string(index=False))

if __name__ == "__main__":
    main()
