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
    check_haumea()
    print("Escalas, dos politropos y equilibrio nominal comprobados.")
    print("Atlas de 128721 puntos. Margen menor o igual a 0,02 en", check_grid())
