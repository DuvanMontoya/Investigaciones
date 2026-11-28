"""Compara la dinámica sobre copias con las fórmulas del artículo."""
from fractions import Fraction
from itertools import combinations_with_replacement
from random import Random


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


def check_extensions():
    rng = Random(13731)
    for n in (3, 4, 7):
        for h in (1, 2, 4):
            size = n + h
            alpha = Fraction(h, size - 2)
            beta = 1 - alpha
            # An equilateral space with h distinct leaves attached at point zero.
            tree = [[0 if i == j else (1 if max(i,j) < n or min(i,j) == 0 else 2)
                     for j in range(size)] for i in range(size)]
            assert profile(tree)[0][1] == alpha
            assert profile([row[:n] for row in tree[:n]])[0][1] == 0
            for repeat in range(4):
                points = [(rng.randrange(11), rng.randrange(11)) for _ in range(size)]
                full = [[sum(abs(x - y) for x, y in zip(a, b)) for b in points]
                        for a in points]
                anchor = [row[:] for row in full]
                small_anchor = [row[:n] for row in anchor[:n]]
                diam = max(map(max, small_anchor))
                for lam in (Fraction(1), Fraction(1, 4), Fraction(2, 5)):
                    full = [row[:] for row in anchor]
                    small = [row[:] for row in small_anchor]
                    bound = Fraction(0)
                    for step in range(5):
                        old = [row[:n] for row in full[:n]]
                        f, restricted, s = profile(full), profile(old), profile(small)
                        for i in range(n):
                            for j in range(i):
                                extra = sum(abs(full[i][k] - full[j][k]) for k in range(n, size))
                                assert f[i][j] == beta * restricted[i][j] + alpha * extra / h
                        full = [[(1-lam)*a + lam*b for a,b in zip(ar, br)] for ar,br in zip(anchor, f)]
                        small = [[(1-lam)*a + lam*b for a,b in zip(ar, br)] for ar,br in zip(small_anchor, s)]
                        bound = lam * (2*beta*bound + alpha*diam)
                        error = max(abs(small[i][j] - full[i][j]) for i in range(n) for j in range(i))
                        assert error <= min(diam, bound)
                        if lam < Fraction(1, 2):
                            assert bound <= lam * alpha * diam / (1 - 2*lam*beta)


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
    check_extensions()
