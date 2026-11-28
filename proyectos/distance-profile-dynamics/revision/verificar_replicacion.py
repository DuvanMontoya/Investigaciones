"""Compara la dinámica sobre copias con las fórmulas del artículo."""
from fractions import Fraction
from itertools import combinations_with_replacement


def profile(matrix):
    n = len(matrix)
    return [[Fraction(sum(abs(matrix[i][k] - matrix[j][k])
                          for k in range(n) if k != i and k != j), n - 2)
             if i != j else 0 for j in range(n)] for i in range(n)]


def expanded(matrix, labels):
    return [[matrix[i][j] for j in labels] for i in labels]


def compressed(matrix, counts):
    n = len(matrix)
    return [[Fraction((counts[i] + counts[j] - 2) * matrix[i][j]
                      + sum(counts[k] * abs(matrix[i][k] - matrix[j][k])
                            for k in range(n) if k != i and k != j),
                      sum(counts) - 2) if i != j else 0
             for j in range(n)] for i in range(n)]


def triangle(a, b, c):
    return [[0, a, b], [a, 0, c], [b, c, 0]]


def check():
    for counts in ((2, 1, 4, 3), (1, 1, 1, 1), (1, 5, 2, 1)):
        labels = [i for i, copies in enumerate(counts) for _ in range(copies)]
        matrix = [[0, 3, 8, 1], [3, 0, 4, 3], [8, 4, 0, 5], [1, 3, 5, 0]]
        actual = expanded(matrix, labels)
        for _ in range(6):
            actual = profile(actual)
            matrix = compressed(matrix, counts)
            assert actual == expanded(matrix, labels)
    for a, b, c in combinations_with_replacement(range(5), 3):
        if c > a + b:
            continue
        for r in (2, 3, 5):
            lam = Fraction(r, 3 * r - 2)
            q, v = 1 - lam, 1 - 2 * lam
            matrix = triangle(a, b, c)
            for t in range(1, 9):
                matrix = compressed(matrix, (r, r, r))
                low = q ** t * (a + c - b) - v ** t * (c - b)
                middle = low + b - a
                assert matrix == triangle(low, middle, middle + v ** t * (c - b))
    print("Comprobadas las matrices expandidas y la fórmula exacta de ocho iteraciones.")


if __name__ == "__main__":
    check()
