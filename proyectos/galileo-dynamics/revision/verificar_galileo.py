"""Contrasta la transcripción, los diez pliegues y los cálculos revisados de Galileo IV."""
import argparse
import csv
from decimal import Decimal
from fractions import Fraction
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



def time_features(distance, model):
    return math.sqrt(distance), {"base": 0, "retardo": 1, "curvatura": distance}[model]


def fit_times(observations, model):
    pairs = [(time_features(x, model), t) for x, t in observations]
    a2 = sum(a*a for (a, b), t in pairs)
    at = sum(a*t for (a, b), t in pairs)
    if model == "base":
        return at/a2, 0
    ab = sum(a*b for (a, b), t in pairs)
    b2 = sum(b*b for (a, b), t in pairs)
    bt = sum(b*t for (a, b), t in pairs)
    determinant = a2*b2-ab*ab
    return (at*b2-bt*ab)/determinant, (a2*bt-ab*at)/determinant


def check_distance_splits(rows):
    models = ("base", "retardo", "curvatura")
    expected = {
        "beisbol": {
            None: (62.3, 61.8, 62.3), 48: (50.0, 119.6, 122.1),
            54: (41.3, 82.4, 62.0), 60: (34.4, 58.5, 36.3),
            66: (32.2, 45.7, 30.9), 72: (30.8, 37.6, 31.2),
        },
        "pingpong": {
            None: (136.5, 138.7, 137.9), 48: (136.6, 89.3, 84.8),
            54: (133.6, 93.4, 88.0), 60: (119.3, 100.4, 114.9),
            66: (120.0, 100.4, 104.9), 72: (122.2, 106.1, 108.4),
        },
    }
    for name, reference in expected.items():
        data = [(int(row["trial"]), int(row["x_in"]), float(row["x_m"]), float(row["t_s"]))
                for row in rows if row["type"] == name and int(row["x_in"]) > 0]
        for cutoff, expected_errors in reference.items():
            errors = {model: [] for model in models}
            for trial in range(1, 6):
                train = [(x, t) for j, inches, x, t in data
                         if j != trial and (cutoff is None or inches <= cutoff)]
                test = [(x, t) for j, inches, x, t in data
                        if j == trial and (cutoff is None or inches > cutoff)]
                for model in models:
                    first, second = fit_times(train, model)
                    if name == "pingpong" and cutoff is None and model == "curvatura":
                        assert second < 0
                    for x, t in test:
                        f1, f2 = time_features(x, model)
                        errors[model].append((first*f1+second*f2-t)**2)
            result = tuple(round(1000*math.sqrt(fmean(errors[model])), 1) for model in models)
            assert result == expected_errors, (name, cutoff, result)
            if cutoff == 60:
                assert len(errors["base"]) == {"beisbol": 25, "pingpong": 24}[name]
                print(name, "RMSE del tramo posterior a 60 pulgadas (ms):", result)


def check_angular_inverse():
    sin_cos = [(Fraction(5, 13), Fraction(12, 13)), (Fraction(3, 5), Fraction(4, 5)),
               (Fraction(4, 5), Fraction(3, 5)), (Fraction(8, 17), Fraction(15, 17))]
    u = Fraction(5, 8)
    (sin1, cos1), (sin2, cos2), (sin3, cos3), (sin4, cos4) = sin_cos
    determinant = sin2*cos1-sin1*cos2
    assert determinant > 0
    for velocity in map(Fraction, ("0", "0.1", "0.3", "0.6", "1", "1.2")):
        q = (1+velocity)/40
        p = velocity**2/20
        point1 = u*sin1-q*cos1
        point2 = u*sin2-q*cos2
        recovered_u = (point2*cos1-point1*cos2)/determinant
        recovered_q = (point2*sin1-point1*sin2)/determinant
        assert (recovered_u, recovered_q) == (u, q)
        assert recovered_u*sin3-recovered_q*cos3 == u*sin3-q*cos3

        y1, y2, y3 = [u*sine-q*cosine-p for sine, cosine in sin_cos[:3]]
        a, b = sin2-sin1, cos1-cos2
        c, d = sin3-sin1, cos1-cos3
        determinant3 = a*d-b*c
        assert determinant3 != 0
        u3 = ((y2-y1)*d-b*(y3-y1))/determinant3
        q3 = (a*(y3-y1)-c*(y2-y1))/determinant3
        p3 = u3*sin1-q3*cos1-y1
        assert (u3, q3, p3) == (u, q, p)
        assert u3*sin4-q3*cos4-p3 == u*sin4-q*cos4-p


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
    check_distance_splits(rows)
    check_angular_inverse()
    print("Reconstrucción racional de dos y tres ángulos y predicción angular comprobadas.")


if __name__ == "__main__":
    main()
