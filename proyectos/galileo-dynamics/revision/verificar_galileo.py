"""Contrasta la transcripción, los diez pliegues y los cálculos revisados de Galileo IV."""
import argparse
import csv
from decimal import Decimal
import hashlib
from itertools import product
import math
from pathlib import Path
from statistics import fmean

ROOT = Path(__file__).resolve().parents[1] / "principal"
SOURCE_SHA = "712536eebfc35d1ef612f6d0215a8c8765a2dd7a40ddcf05fb04d2f2fc9af9b8"


def read_csv(path):
    with path.open(encoding="utf-8-sig", newline="") as handle:
        return list(csv.DictReader(handle))


def check_source(path, rows):
    assert hashlib.sha256(path.read_bytes()).hexdigest() == SOURCE_SHA
    raw = read_csv(path)
    assert len(raw) == 160
    names = {"baseball": "beisbol", "pong": "pingpong"}
    source = {(names[r["type"]], r["trial"], r["x_in"]): Decimal(r["t_s"])
              for r in raw if r["t_s"] != "NA"}
    assert source == {(r["type"], r["trial"], r["x_in"]): Decimal(r["t_s"]) for r in rows}
    assert [(r["type"], r["trial"], r["x_in"]) for r in raw if r["t_s"] == "NA"] == [("pong", "1", "90")]


def check_object(name, radius, inertia, rows, folds):
    theta = math.radians(24)
    g = 9.80665
    ratio = math.sqrt(1 - (0.01 / radius)**2)
    kappa = inertia / ratio**2
    ideal = g * math.sin(theta) / (1+kappa)
    friction = ratio * kappa / (1+kappa) * math.tan(theta)
    assert round(friction, 4) == {"beisbol": 0.1293, "pingpong": 0.1814}[name]
    data = [(int(r["trial"]), float(r["x_m"]), float(r["t_s"])) for r in rows
            if r["type"] == name and float(r["x_m"]) > 0]
    assert len(data) == (75 if name == "beisbol" else 74)
    assert all(t >= math.sqrt(2*x/(g*math.sin(theta))) for _, x, t in data)
    error_fit, error_ideal = [], []
    for trial in range(1, 6):
        train = [(x,t) for j,x,t in data if j != trial]
        test = [(x,t) for j,x,t in data if j == trial]
        c = sum(math.sqrt(x)*t for x,t in train)/sum(x for x,_ in train)
        fit = [(c*math.sqrt(x)-t)**2 for x,t in test]
        baseline = [(math.sqrt(2*x/ideal)-t)**2 for x,t in test]
        ref = folds[name, trial]
        for value, field in [(c,"C_calibrado_s_sqrt_m"), (math.sqrt(fmean(fit)),"rmse_galileo_C_calibrado_s"),
                             (math.sqrt(fmean(baseline)),"rmse_fisico_s")]:
            assert math.isclose(value, float(ref[field]), abs_tol=1e-12)
        error_fit.extend(fit)
        error_ideal.extend(baseline)
    rms = tuple(round(1000*math.sqrt(fmean(err)),1) for err in (error_ideal,error_fit))
    assert rms == {"beisbol": (716.5,62.3), "pingpong": (671.6,136.5)}[name]

    # Integer milliseconds keep the discrete bootstrap order statistics exact.
    times = [int(Decimal(r["t_s"])*1000) for r in rows if r["type"]==name and r["x_in"]=="84"]
    assert len(times) == 5
    t0 = math.sqrt(2*84*0.0254/ideal)
    means = sorted(sum(sample)/5000-t0 for sample in product(times, repeat=5))
    ci = tuple(means[math.ceil(q*len(means))-1] for q in (.025,.975))
    assert tuple(round(v,3) for v in ci) == {"beisbol": (.934,.974), "pingpong": (.810,.986)}[name]
    assert all(t/1000-t0 > .75 for t in times)
    print(name, "RMSE (ms)", rms, "bootstrap", tuple(round(v,6) for v in ci))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--fuente", type=Path, help="CSV publicado por los autores, en la revisión citada.")
    args = parser.parse_args()
    rows = read_csv(ROOT / "datos/sharma_2026_original_transcripcion.csv")
    if args.fuente:
        check_source(args.fuente, rows)
    assert len(rows) == 159
    assert all(Decimal(r["x_m"]) == Decimal(r["x_in"])*Decimal(".0254") for r in rows)
    folds = {(r["objeto"], int(r["ensayo"])): r for r in read_csv(ROOT / "tablas/cv_galileo_flexible_vs_ideal.csv")}
    assert len(folds) == 10
    check_object("beisbol", .0365, 2/5, rows, folds)
    check_object("pingpong", .020, 2/3, rows, folds)


if __name__ == "__main__":
    main()
