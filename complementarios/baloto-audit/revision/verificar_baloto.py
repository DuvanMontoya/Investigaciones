"""Reproduce los contrastes de retardos y la prueba condicional del orden."""
from collections import Counter
from fractions import Fraction
from itertools import combinations, permutations, product
from math import comb, sqrt
from pathlib import Path

import numpy as np


BASE = Path(__file__).resolve().parents[1]
SOURCE = BASE/"originales/reproducible/baloto_revision/oficial_retranscrito.txt"
WEIGHTS = [comb(5, k)*comb(38, 5-k) for k in range(6)]


def read_draws(path):
    rows = [line.split() for line in path.read_text(encoding="utf8").splitlines()]
    dates = [row[0] for row in rows]
    assert len(set(dates)) == 100 and sorted(dates, reverse=True) == dates
    draws = [set(map(int, row[1:6])) for row in rows]
    assert all(len(draw) == 5 and min(draw) >= 1 and max(draw) <= 43 for draw in draws)
    return draws


def exact_lag_tails(draws):
    counts = [1]
    exact = {}
    for pairs in range(1, len(draws)):
        updated = [0]*(len(counts)+5)
        for j, count in enumerate(counts):
            for k, weight in enumerate(WEIGHTS):
                updated[j+k] += count*weight
        counts = updated
        lag = len(draws)-pairs
        if lag > 5:
            continue
        overlaps = [len(a & b) for a, b in zip(draws, draws[lag:])]
        observed = sum(overlaps)
        total = sum(counts)
        assert total == comb(43, 5)**pairs
        mean = Fraction(25*pairs, 43)
        radius = abs(43*observed-25*pairs)
        tail = Fraction(sum(c for i, c in enumerate(counts) if abs(43*i-25*pairs) >= radius), total)
        exact[lag] = pairs, observed, mean, tail
        if lag == 1:
            assert Counter(overlaps) == {0: 56, 1: 35, 2: 8}
            assert mean == Fraction(sum(j*c for j, c in enumerate(counts)), total)
            assert round(float(tail), 8) == 0.33983241
    return exact


def overlap_matrix(draws):
    n = len(draws)
    values = [[0]*n for _ in draws]
    for i, j in combinations(range(n), 2):
        values[i][j] = values[j][i] = len(draws[i] & draws[j])
    return values


def permutation_moments(values):
    n = len(values)
    weights = [values[i][j] for i, j in combinations(range(n), 2)]
    edge_sum = sum(weights)
    squares = sum(w*w for w in weights)
    shared = sum((sum(row)**2-sum(w*w for w in row))//2 for row in values)
    disjoint = (edge_sum**2-squares)//2-shared
    mean = Fraction(2*edge_sum, n)
    second = Fraction(2*squares, n)+Fraction(4*shared+8*disjoint, n*(n-1))
    return mean, second-mean**2


def check_permutation_moments():
    draws = [{1, 3}, {1, 2}, {3, 4}, {3, 4}, {1, 4}]
    values = overlap_matrix(draws)
    results = [sum(values[i][j] for i, j in zip(order, order[1:]))
               for order in permutations(range(len(draws)))]
    mean = Fraction(sum(results), len(results))
    variance = Fraction(sum(y*y for y in results), len(results))-mean**2
    assert (mean, variance) == permutation_moments(values)



def check_forest_and_cycle():
    urn = [set(pair) for pair in combinations(range(4), 2)]
    nodes = len(urn)
    hypergeom = {0: 1, 1: 4, 2: 1}
    forest = Counter()
    cycle = 0
    for a, b, c, d in product(urn, repeat=4):
        common = len(a & b), len(a & c), len(b & d)
        forest[common] += 1
        cycle += (a == b == c)
    assert all(forest[(i, j, k)] == hypergeom[i]*hypergeom[j]*hypergeom[k]*nodes
               for i, j, k in product(range(3), repeat=3))
    assert Fraction(cycle, nodes**4) == Fraction(1, nodes**2)
    assert Fraction(cycle, nodes**4) != Fraction(1, nodes**3)


def conditional_test(draws):
    values = overlap_matrix(draws)
    mean, variance = permutation_moments(values)
    counts = Counter(number for draw in draws for number in draw)
    assert mean == Fraction(sum(c*(c-1) for c in counts.values()), len(draws))
    observed = sum(values[i][i+1] for i in range(len(draws)-1))
    radius = abs(observed*mean.denominator-mean.numerator)
    matrix = np.array(values, dtype=np.int32)
    rng = np.random.default_rng(20261127)
    total = 100_000
    extremes = 0
    for _ in range(100):
        order = np.array([rng.permutation(len(draws)) for _ in range(total//100)])
        totals = matrix[order[:, :-1], order[:, 1:]].sum(axis=1)
        distances = abs(totals*mean.denominator-mean.numerator)
        extremes += int(np.count_nonzero(distances >= radius))
    probability = Fraction(extremes+1, total+1)
    error = sqrt(float(probability*(1-probability))/total)
    return mean, variance, probability, extremes, error


if __name__ == "__main__":
    data = read_draws(SOURCE)
    check_permutation_moments()
    check_forest_and_cycle()
    results = sorted(exact_lag_tails(data).items())
    assert [record[1] for _, record in results] == [51, 51, 50, 67, 50]
    assert [round(float(record[3]), 8) for _, record in results] == [
        0.33983241, 0.41514120, 0.37176382, 0.09941648, 0.45284151,
    ]
    for lag, (pairs, observed, mean, tail) in results:
        print(lag, pairs, observed, f"{float(mean):.6f}", f"{float(tail):.8f}",
              f"{float(min(1, 5*tail)):.8f}")
    mean, variance, tail, extremes, error = conditional_test(data)
    assert (mean, variance) == (Fraction(567, 10), Fraction(13447, 300))
    assert extremes == 41218 and tail == Fraction(41219, 100001)
    print("Permutar el orden:", mean, variance, float(tail), extremes, error)
