"""Referencia por componentes iniciales para la transferencia a AquaNet."""
import argparse
import csv
from fractions import Fraction
from itertools import combinations
from math import comb

import numpy as np

from verificar_aquanet import BASE, EXTRA, HERE, OUTCOMES, PERCENTAGES, predictions, read, sources


def initial_components(neighbors):
    """Identifica una vez el componente inicial de cada nodo."""
    labels = [-1]*len(neighbors)
    sizes = []
    for node in range(len(neighbors)):
        if labels[node] != -1:
            continue
        component = len(sizes)
        labels[node] = component
        queue = [node]
        for source in queue:
            for target in neighbors[source]:
                if labels[target] == -1:
                    labels[target] = component
                    queue.append(target)
        sizes.append(len(queue))
    return labels, sizes


def allocations(sizes, removed, maximum):
    """Cuenta las retiradas cuyo mayor conteo superviviente no supera maximum."""
    counts = [1]+[0]*removed
    for size in sizes:
        low = max(0, size-maximum)
        weights = [(j, comb(size, j)) for j in range(low, min(removed, size)+1)]
        next_counts = [0]*(removed+1)
        for previous, count in enumerate(counts):
            if not count:
                continue
            for j, weight in weights:
                if previous+j > removed:
                    break
                next_counts[previous+j] += count*weight
        counts = next_counts
    return counts[removed]


def expected_maximum(sizes, removed):
    total = sum(sizes)
    largest = max(sizes)
    upper = min(largest, total-removed)
    lower = max(1, largest-removed)
    ways = comb(total, removed)
    shortfall = sum(allocations(sizes, removed, h) for h in range(lower, upper))
    return Fraction(upper*ways-shortfall, ways)


def check_exact_reference():
    for sizes in ((6,), (1, 1, 1, 1), (3, 2, 1), (4, 3, 3), (4, 4, 1, 1)):
        labels = [i for i, size in enumerate(sizes) for _ in range(size)]
        n = len(labels)
        for removed in range(n):
            maxima = []
            for kept in combinations(range(n), n-removed):
                survivors = [0]*len(sizes)
                for node in kept:
                    survivors[labels[node]] += 1
                maxima.append(max(survivors))
            assert Fraction(sum(maxima), len(maxima)) == expected_maximum(sizes, removed)
            assert all(allocations(sizes, removed, h) == sum(m <= h for m in maxima)
                       for h in range(1, max(sizes)+1))


def from_sources():
    for cohort, name, habitat, neighbors in sources():
        n = len(neighbors)
        labels, sizes = initial_components(neighbors)
        order = sorted(range(n), key=lambda node: (-len(neighbors[node]), node))
        uniform = expected = Fraction(0)
        directed_maxima = []
        for percent in PERCENTAGES:
            removed = max(1, n*percent//100)
            uniform += min(max(sizes), n-removed)
            survivors = sizes.copy()
            for node in order[:removed]:
                survivors[labels[node]] -= 1
            directed_maxima.append(max(survivors))
            expected += expected_maximum(sizes, removed)
        denominator = n*len(PERCENTAGES)
        yield [cohort, name, habitat, str(n), " ".join(map(str, sorted(sizes, reverse=True))),
               " ".join(map(str, directed_maxima)), str(uniform/denominator),
               str(Fraction(sum(directed_maxima), denominator)), str(expected/denominator)]


def compare(records, excluded_habitat=None):
    train = [r for r in records if r["coleccion"] == "Zurich"]
    test = [r for r in records if r["coleccion"] == "AquaNet" and r["habitat"] != excluded_habitat]
    assert len(train) == 54 and len(test) == (12 if excluded_habitat is None else 10)
    for target in OUTCOMES:
        key = "cota_grado" if target == "grado_inicial" else "referencia_azar"
        upper_key = "cota_grado" if target == "grado_inicial" else "cota_uniforme"
        y = np.array([float(r[target]) for r in test])
        reference = np.array([float(Fraction(r[key])) for r in test])
        upper = np.array([float(Fraction(r[upper_key])) for r in test])
        lower = np.array([1/int(r["n"]) for r in test])
        assert np.all((lower-1e-10 <= y) & (y <= upper+1e-10))
        # Las respuestas se centran en la referencia antes de ajustar.
        deficits = [dict(r, deficit=float(Fraction(r[key]))-float(r[target])) for r in train]
        prior_error = None
        for model, pred in (
            ("referencia", reference),
            ("directo_clasico", predictions(train, test, BASE, target)),
            ("directo_perfiles", predictions(train, test, BASE+EXTRA, target)),
            ("deficit_clasico", reference-predictions(deficits, test, BASE, "deficit")),
            ("deficit_perfiles", reference-predictions(deficits, test, BASE+EXTRA, "deficit")),
        ):
            guess = np.clip(pred, lower, upper)
            error = (guess-y)**2
            wins = ""
            if model.endswith("perfiles"):
                wins = str(np.count_nonzero(error < prior_error-1e-14))
            prior_error = error
            yield [target, model, f"{np.sqrt(error.mean()):.9f}", wins,
                   str(np.count_nonzero((pred > upper+1e-10) | (pred < lower-1e-10))),
                   str(np.count_nonzero(y > reference+1e-10))]


TABLE = ("coleccion", "red", "habitat", "n", "tamanos_componentes", "maximos_grado",
         "cota_uniforme", "cota_grado", "referencia_azar")
RESULTS = ("respuesta", "modelo", "rmse", "mejoras_sobre_clasico",
           "predicciones_fuera_de_cota", "observaciones_sobre_referencia")


def join_references(data, references):
    indexed = {(row["coleccion"], row["red"]): row for row in references}
    assert len(indexed) == len(references) == len(data) == 66
    result = []
    for row in data:
        ref = indexed[row["coleccion"], row["red"]]
        assert (row["n"], row["habitat"]) == (ref["n"], ref["habitat"])
        sizes = list(map(int, ref["tamanos_componentes"].split()))
        assert sum(sizes) == int(row["n"]) and len(sizes) == int(row["componentes"])
        assert list(sorted(sizes, reverse=True)) == sizes
        n = int(row["n"])
        depths = [max(1, n*percent//100) for percent in PERCENTAGES]
        caps = [min(max(sizes), n-k) for k in depths]
        denominator = n*len(depths)
        upper = Fraction(ref["cota_uniforme"])
        assert upper == Fraction(sum(caps), denominator)
        observed = Fraction(ref["referencia_azar"])
        assert observed == sum(expected_maximum(sizes, k) for k in depths)/denominator
        maxima = list(map(int, ref["maximos_grado"].split()))
        assert sorted(maxima, reverse=True) == maxima
        assert len(maxima) == len(caps)
        assert all(1 <= m <= cap for m, cap in zip(maxima, caps))
        assert Fraction(ref["cota_grado"]) == Fraction(sum(maxima), denominator)
        lower = Fraction(1, n)
        assert all(lower <= Fraction(ref[key]) <= upper for key in ("cota_grado", "referencia_azar"))
        result.append(dict(row, **ref))
    return result


def compare_without_one_habitat(records):
    habitats = sorted({r["habitat"] for r in records if r["coleccion"] == "AquaNet"})
    assert len(habitats) == 6
    wins = {target: [0, 0] for target in OUTCOMES}
    for habitat in habitats:
        results = {(target, model): float(rmse)
                   for target, model, rmse, *_ in compare(records, excluded_habitat=habitat)}
        for target, counters in wins.items():
            for i, stage in enumerate(("directo", "deficit")):
                counters[i] += results[target, stage+"_perfiles"] < results[target, stage+"_clasico"]
    return wins


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--fuentes", action="store_true", help="Reconstruye los componentes desde los grafos públicos")
    flags = parser.parse_args()
    check_exact_reference()
    data = read(HERE/"transferencia_66_redes.csv")
    references = read(HERE/"referencias_componentes_66.csv")
    if flags.fuentes:
        assert list(from_sources()) == [[row[key] for key in TABLE] for row in references]
    records = join_references(data, references)
    comparisons = list(compare(records))
    archive = read(HERE/"comparacion_componentes.csv")
    assert len(comparisons) == 20
    assert comparisons == [[row[key] for key in RESULTS] for row in archive]
    print("Referencias combinatorias exactas, 66 redes y 20 comparaciones comprobadas.")
    without = compare_without_one_habitat(records)
    assert without == {"grado_inicial": [5, 1], "azar_20261010": [6, 0],
                       "azar_20261127": [6, 1], "azar_260919": [6, 0]}
    print("Mejoras al retirar cada hábitat de la evaluación:", without)
