"""Recalcula la tabla sintética y el ejemplo de igualdad directamente desde las distancias."""
import json
from fractions import Fraction
from itertools import combinations
from pathlib import Path
from statistics import mean

RESULTS = Path(__file__).resolve().parents[1] / "principal/resultados"


def operator(matrix):
    n = len(matrix)
    return [[sum(Fraction(abs(matrix[i][k] - matrix[j][k]), n - 2)
                 for k in range(n) if k != i and k != j) if i != j else 0
             for j in range(n)] for i in range(n)]


def main():
    matrix = [[0, 11, 10, 10], [11, 0, 1, 1], [10, 1, 0, 0], [10, 1, 0, 0]]
    for expected in (2, 2, 2, 1):
        assert sum(matrix[i][j] for i, j in combinations((1, 2, 3), 2)) == expected
        matrix = operator(matrix)
    table = {
        "blobs2": (.322, .398, .207, .982), "blobs3": (.975, .977, .976, .987),
        "circles": (.006, .085, .035, .028), "moons": (.577, .487, .584, .606),
        "ellipses3": (.650, .538, .601, .773), "xor": (-.008, .008, -.008, .237),
        "noise8": (.000, .001, .000, .530),
    }
    experiments = json.loads((RESULTS / "benchmark.json").read_bytes())["sinteticos"]
    for name, published in table.items():
        rows = experiments[name]["observaciones"]
        assert len(rows) == 30
        actual = tuple(round(mean(r[key] for r in rows), 3)
                       for key in ("avg_raw", "O2", "mix_05", "spectral10"))
        assert actual == published, (name, actual)
    print("Igualdad exacta en tres pasos y 28 medias de 30 semillas verificadas.")


if __name__ == "__main__":
    main()
