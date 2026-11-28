"""Controles exactos del momento mixto en los nueve campos de clase uno."""
from fractions import Fraction
from math import gcd, isqrt, lcm, prod


DISCRIMINANTES = (-3, -4, -7, -8, -11, -19, -43, -67, -163)
LIMITE = 240


def factorizaciones(limite):
    factores = [{} for _ in range(limite + 1)]
    for p in range(2, limite + 1):
        if factores[p]:
            continue
        potencia = p
        while potencia <= limite:
            for m in range(potencia, limite + 1, potencia):
                factores[m][p] = factores[m].get(p, 0) + 1
            potencia *= p
    return factores


def caracter(delta, p):
    if delta % p == 0:
        return 0
    if p == 2:
        return 1 if delta % 8 in (1, 7) else -1
    return 1 if pow(delta % p, (p - 1) // 2, p) == 1 else -1


def respuesta(delta, p, e):
    chi = caracter(delta, p)
    if e == 0 or chi == 1:
        return Fraction(1)
    if chi == 0:
        return Fraction(3 if delta == -8 else 1, p**e)
    if p == 2:
        return Fraction(3 * 2**e - 1, 2**(e + 1))
    return Fraction(p**e * (p + 1) - 2, p**e * (p - 1))


def normas_de_elementos(delta, x):
    # 4 Norm(z) = u² + |delta| v², u congruente con delta*v módulo 2.
    # Las dos coordenadas pueden tomarse no negativas por simetría.
    normas = set()
    for v in range(isqrt(4 * x * x // abs(delta)) + 1):
        tope = isqrt(4 * x * x - abs(delta) * v * v)
        for u in range((delta * v) % 2, tope + 1, 2):
            normas.add((u * u + abs(delta) * v * v) // 4)
    return normas


def comprobar(delta, x, factores):
    normas = normas_de_elementos(delta, x)
    n = [0] + [sum(r*r - c*c in normas for c in range(1, r)) for r in range(1, x+1)]
    indicadores = [False] + [
        all(e % 2 == 0 or caracter(delta, p) != -1 for p, e in fs.items())
        for fs in factores[1:]
    ]
    assert all(indicadores[a] == (a in normas) for a in range(1, 2*x+1))
    pares = [sum(indicadores[a] and indicadores[t-a] for a in range(1, (t+1)//2))
             for t in range(2*x+1)]
    nucleos = [d for d in range(1, 2*x+1)
               if all(e == 1 and caracter(delta, p) == -1 for p, e in factores[d].items())]
    h, g = [0], [0]
    for fs in factores[1:x+1]:
        h.append(prod(respuesta(delta, p, e) for p, e in fs.items()))
        g.append(prod(respuesta(delta, p, e) - respuesta(delta, p, e-1)
                      for p, e in fs.items()))
    expandido = [0] * (x+1)
    for q in range(1, x+1):
        for r in range(q, x+1, q):
            expandido[r] += g[q]
    assert expandido == h
    s = [0] + [sum(n[q::q]) for q in range(1, x+1)]
    energia = sum(a*a for a in n)
    for q in range(1, x+1):
        triangular = 0
        for d in nucleos:
            paso = lcm(q, d // gcd(d, 2))
            alpha = 2 * paso // d
            triangular += sum(pares[alpha*m] for m in range(1, x//paso + 1))
        assert triangular == s[q], (delta, q)
        assert s[q]**2 <= (x//q) * energia
        media = sum(g[d] * (x//lcm(q, d)) for d in range(1, x+1))
        assert media == sum(h[q::q])
    mixto = sum(a*b for a, b in zip(n, h))
    assert mixto == sum(g[q]*s[q] for q in range(1, x+1))
    for corte in (1, 5, 20, 60):
        resto = mixto - sum(g[q]*s[q] for q in range(1, corte+1))
        assert abs(resto) <= sum(abs(g[q])*s[q] for q in range(corte+1, x+1))
    if delta != -8:
        p = 2 if delta == -4 else -delta
        for q in range(1, x+1):
            if q % p == 0:
                continue
            potencia = p
            while potencia*q <= x:
                assert s[potencia*q] == sum(n[r] for r in range(q, x//potencia + 1, q))
                potencia *= p
        # Suma geométrica exacta del factor ramificado, incluida su cola.
        razon = Fraction(1, p**3)
        primer = (respuesta(delta, p, 1) - 1) / p**2
        esperado = (1 - Fraction(1, p**2)) / (1 - razon)
        assert 1 + primer / (1 - razon) == esperado
        if delta == -4:
            assert esperado == Fraction(6, 7)
    return mixto


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Ejecute sin la opción -O para activar las comprobaciones.")
    fs = factorizaciones(2 * LIMITE)
    for discriminante in DISCRIMINANTES:
        valor = comprobar(discriminante, LIMITE, fs)
        assert valor > 0
    print("Nueve discriminantes y 240 radios por campo. Verificadas 2160 sumas en múltiplos, "
          "las identidades del momento mixto y el factor ramificado en ocho casos.")
