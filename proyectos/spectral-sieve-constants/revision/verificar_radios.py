"""Controles exactos de los productos y de los conteos gaussianos."""
from collections import Counter
from fractions import Fraction
from itertools import product
from math import isqrt, prod

from sympy import kronecker_symbol, primerange


def divisores(n):
    for d in range(1, isqrt(n) + 1):
        if n % d == 0:
            yield d
            if n != d * d:
                yield n // d


def r2(n):
    if n == 0:
        return 1
    return 4 * sum(1 if d % 4 == 1 else -1 for d in divisores(n) if d % 2)


def cambio(disc, p):
    chi = int(kronecker_symbol(-disc, p))
    if chi == 1:
        return Fraction((p - 1) ** 2, p*p - p + 1)
    if chi == -1:
        return Fraction(p*p - 1, p*p - p - 1)
    return Fraction(p - 1, p - 2)


def comprobar_ley():
    primos = (3, 5, 7, 11)
    periodo = prod(primos)
    for disc in (3, 4, 7, 15, 20):
        b = [cambio(disc, p) for p in primos]
        muestra = Counter(prod(v for p, v in zip(primos, b) if r % p == 0)
                          for r in range(1, periodo + 1))
        modelo = Counter()
        for bits in product((0, 1), repeat=len(primos)):
            valor = prod(v for bit, v in zip(bits, b) if bit)
            peso = prod(1 if bit else p-1 for bit, p in zip(bits, primos))
            modelo[valor] += peso
        assert modelo == muestra
        for j in (-2, -1, 0, 1, 2, 3):
            media = sum(Fraction(z)**j * n for z, n in muestra.items()) / periodo
            euler = prod(1 + (v**j - 1) / p for p, v in zip(primos, b))
            assert media == euler
    print('5 leyes exactas sobre 1155 radios y 30 momentos de productos truncados.')


def comprobar_factores():
    for r in (1, 2, 3, 5, 6, 15, 35):
        a = 4*r*r
        for p in primerange(2, 50):
            chi = int(kronecker_symbol(-4, p))
            nu = sum((x*x + y*y - a) % p == 0 for x in range(p) for y in range(p))
            local = Fraction(p*p - nu, p*(p-1))
            base = 1 + Fraction(chi, p*(p-1))
            ajuste = Fraction((p-1)*(p-chi), p*p-p+chi) if a % p == 0 else 1
            assert local == base*ajuste
    print('105 factores locales cotejados con la serie singular publicada.')


def comprobar_puntos():
    primos = set(primerange(2, 100_001))
    for r in (*range(1, 49), 50, 100):
        a = 4*r*r
        hist = Counter(a-x*x-y*y for x in range(-2*r, 2*r+1)
                       for y in range(-2*r, 2*r+1) if a-x*x-y*y in primos)
        por_norma = {p: multiplicidad for p in primos if p < a
                     if (multiplicidad := r2(a-p)) > 0}
        assert hist == por_norma
        ejes = 4*sum(a-x*x in primos for x in range(1, 2*r))
        assert ejes == 4*int(4*r-1 in primos)
        if r in (5, 25, 50, 100):
            print(f'R={r}: {len(hist)} primos distintos, {sum(hist.values())} puntos positivos.')
    for r in (1, 3, 5, 7):
        a = 4*r*r
        for h in (12, 24, 48):
            hist = Counter(x*x+y*y-a for x in range(-h, h+1)
                           for y in range(-h, h+1) if x*x+y*y-a in primos)
            for p, cantidad in hist.items():
                assert cantidad <= r2(p+a)
            totales = []
            for limite in (h*h, 2*h*h):
                n = sum(r2(p+a) for p in primos if p+a <= limite)
                l = isqrt(limite)
                disco = sum(x*x+y*y <= limite and x*x+y*y-a in primos
                            for x in range(-l, l+1) for y in range(-l, l+1))
                assert n == disco
                totales.append(n)
            puntos = sum(hist.values())
            assert totales[0] <= puntos <= totales[1]
            if r == 5:
                print(f'H={h}: disco interior {totales[0]}, caja {puntos}, '
                      f'disco exterior {totales[1]}, primos distintos {len(hist)}.')
    print('50 discos positivos y 12 cajas con sus 24 discos de comparación.')


if __name__ == '__main__':
    comprobar_ley()
    comprobar_factores()
    comprobar_puntos()
