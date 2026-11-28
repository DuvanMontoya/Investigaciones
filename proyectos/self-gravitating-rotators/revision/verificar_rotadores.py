"""Contrastes independientes de las tablas y del modelo de primer evento."""
import csv
import math
from collections import Counter
from pathlib import Path

import mpmath as mp


DATA = Path(__file__).resolve().parents[1] / "principal" / "data"
G = 6.67430e-11
LIGHT_SPEED = 299792458


def rows(filename):
    with (DATA / filename).open(encoding="utf-8", newline="") as handle:
        return list(csv.DictReader(handle))


def check_scales():
    for row in rows("observational_rotators_corrected.csv"):
        mass = float(row["masa_kg"])
        re = 1000 * float(row["R_e_km"])
        rv = 1000 * float(row["R_V_km"])
        omega = math.tau / (abs(float(row["P_rot_h"])) * 3600)
        values = (omega**2 * re**3 / (G * mass), G*mass/(re*LIGHT_SPEED**2),
                  G*mass/(rv*LIGHT_SPEED**2), re/rv)
        for field, value in zip(("q", "C_e", "C_V", "C_ratio"), values):
            assert math.isclose(value, float(row[field]), rel_tol=2e-14)
    poly = {float(r["n"]): r for r in rows("polytrope_beta_correction.csv")}
    for n, k in ((0, 0.4), (1, 2*(1-6/math.pi**2)/3)):
        assert abs(float(poly[n]["k"]) - k) < 2e-9
        assert abs(float(poly[n]["beta_over_q_over_3"]) - k*(5-n)/2) < 4e-9


def lane_emden_inverse(n, intervals):
    """Integrate at fixed enthalpy, with theta=(1-u^2)^2, up to u=1."""
    def slope(u, state):
        if u == 0:
            return (0.0, 0.0, 0.0)
        y, v, w = state
        scale = 4*(1-u*u)/(u*y*v)
        density = (1-u*u)**(2*n)
        return ((8*(1-u*u)/v-2*y)/u, (density-3*v)*scale, (density-5*w)*scale)

    def advance(base, step, rate):
        return tuple(value+step*change for value, change in zip(base, rate))

    state = (12.0, 1/3, 1/5)
    h = 1/intervals
    for i in range(intervals):
        u = i/intervals
        k1 = slope(u, state)
        k2 = slope(u+h/2, advance(state, h/2, k1))
        k3 = slope(u+h/2, advance(state, h/2, k2))
        k4 = slope((i+1)/intervals, advance(state, h, k3))
        state = tuple(value+h*(a+2*b+2*c+d)/6
                      for value, a, b, c, d in zip(state, k1, k2, k3, k4))
    y, v, w = state
    xi = math.sqrt(y)
    k = 2*w/(3*v)
    return xi, -xi*v, k, (5-n)*k/2


def check_polytropes():
    table = Path(__file__).with_name("politropos_revisados.csv")
    with table.open(encoding="utf8", newline="") as handle:
        revised = list(csv.DictReader(handle))
    original = rows("polytrope_beta_correction.csv")
    assert [r["n"] for r in revised] == [r["n"] for r in original]
    fields = ("xi1", "theta_prime_surface", "k", "beta_over_q_over_3")
    for saved, old in zip(revised, original):
        n = float(old["n"])
        coarse = lane_emden_inverse(n, 1024)
        fine = lane_emden_inverse(n, 2048)
        assert all(abs(a-b) < 2e-10 for a, b in zip(coarse, fine))
        for key, value in zip(fields, fine):
            assert abs(value-float(saved[key])) < 6e-11
            assert f"{value:.6f}" == f"{float(old[key]):.6f}"
    assert abs(lane_emden_inverse(1,2048)[1]+1/math.pi) < 1e-11


def jacobi(c):
    axes = (mp.mpf(1161), mp.mpf(852), mp.mpf(c))
    a, b, c = axes
    coeff = [2*a*b*c/3 * mp.elliprd(axes[(i+1)%3]**2, axes[(i+2)%3]**2, axes[i]**2)
             for i in range(3)]
    assert abs(sum(coeff)-2) < mp.mpf("1e-40")
    return coeff[0] - coeff[2]*(c/a)**2, coeff[1] - coeff[2]*(c/b)**2


def check_haumea():
    mp.mp.dps = 50
    qa, qb = jacobi(513)
    row, = rows("haumea_jacobi_check.csv")
    for field, value in (("Qa", qa), ("Qb", qb), ("symmetric_residual", 2*abs(qa-qb)/(qa+qb))):
        assert abs(mp.mpf(row[field])-value) < mp.mpf("2e-14")
    def residual(c):
        qa, qb = jacobi(c)
        return qb-qa
    assert residual("571.08") * residual("571.09") < 0
    rho = 4.006e21/(4*math.pi*1161*852*513*1e9/3)
    qomega = (math.tau/(3600*3.9155))**2/(2*math.pi*G*rho)
    assert abs(qomega-0.251398) < 5e-7

    c_eq = mp.findroot(residual, (570, 572))
    q_eq = jacobi(c_eq)[0]
    rho_eq = mp.mpf("4.006e21")/(4*mp.pi*1161*852*c_eq*10**9/3)
    period_eq = 2*mp.pi/mp.sqrt(2*mp.pi*G*rho_eq*q_eq)/3600
    mass_eq = mp.mpf("4.006e21")*(period_eq/mp.mpf("3.9155"))**2
    assert abs(period_eq-mp.mpf("4.88117619")) < mp.mpf("1e-8")
    assert abs(mass_eq/mp.mpf("6.225661e21")-1) < mp.mpf("1e-7")


def smooth(s, a, b):
    u = min(1, max(0, (s-a)/(b-a)))
    return u*u*(3-2*u)


def check_grid():
    names = ("Jsec", "K", "corot", "tor", "frag")
    expected = {row["evento"]: int(row["celdas"]) for row in rows("phenomenological_event_counts.csv")}
    winners = Counter()
    fragile = 0
    for j in range(321):
        s = 0.98*j/320
        nc = 0.808 + 0.75*s**1.2
        corot = smooth(s, 0.45, 0.95)
        tor = smooth(s, 0.68, 0.98)
        frag = smooth(s, 0.60, 0.98)
        for i in range(401):
            n = 3*i/400
            raw_j = -1 + 0.8*(n/nc)**2 + 0.2*s
            raw = (raw_j, raw_j-(n-nc), 1.5-2.2*corot+0.12*(n-1.8)**2,
                   1.45-2.3*tor+0.12*(n-1.2)**2, 1.7-(2+0.1*n)*frag)
            winners[names[raw.index(min(raw))]] += 1
            first, second = sorted(raw)[:2]
            margin = 1/(1+math.exp(-second))-1/(1+math.exp(-first))
            fragile += margin <= 0.02
    assert winners == expected
    assert fragile == 36353
    return fragile


if __name__ == "__main__":
    check_scales()
    check_polytropes()
    check_haumea()
    print("Escalas, cinco politropos y período y masa del equilibrio de Jacobi comprobados.")
    print("Atlas de 128721 puntos. Margen menor o igual a 0,02 en", check_grid())
