"""Certificado exacto de una órbita simple de 17 ramas para m=18."""

from math import prod
import sympy as sp

PRIME = 23
TRIALS = 18
z = sp.symbols("z")


def polynomial(expression):
    return sp.Poly(expression, z, modulus=PRIME)


# Se dan los coeficientes del módulo en orden descendente.
modulus = sp.Poly.from_list(
    [1, 0, 13, 20, 9, 1, 5, 22, 6, 4, 16, 3, 19, 8, 18, 10, 12, 15],
    gens=z,
    modulus=PRIME,
)


def field_power(base, exponent):
    result = polynomial(1)
    while exponent:
        if exponent % 2:
            result = (result * base) % modulus
        base = (base * base) % modulus
        exponent //= 2
    return result


s = polynomial(z)
# Al ser 17 primo, basta excluir factores lineales y dividir X^(23^17)-X.
frobenius = field_power(s, PRIME)
assert (frobenius - s).gcd(modulus).degree() == 0
for _ in range(16):
    frobenius = field_power(frobenius, PRIME)
assert frobenius == s

weights = [3, 16, 7, 11, 10, 20, 20, 5, 18, 1, 15, 21, 12, 13, 16, 5, 6, 17, 15]
assert len(weights) == TRIALS + 1 and sum(weights) % PRIME == 1
a, b = polynomial(1), s - 1
zero = polynomial(0)


def inverses(start):
    # La inversión de cada denominador comprueba que el punto evita los polos.
    return [sp.invert(start + j, modulus) for j in range(TRIALS)]


ia, ib, isum = map(inverses, (a, b, s))
common_score = sum(isum, zero)
common_second = sum((t*t for t in isum), zero) % modulus
score_a = score_b = haa = hbb = zero
for x, weight in enumerate(weights):
    # Derivadas de log q_x para la categoría x, sin usar los conteos acumulados.
    score_a += weight * (sum(ia[:x], zero) - common_score)
    score_b += weight * (sum(ib[:TRIALS-x], zero) - common_score)
    haa += weight * (common_second - sum((u*u for u in ia[:x]), zero))
    hbb += weight * (common_second - sum((u*u for u in ib[:TRIALS-x]), zero))
assert (score_a % modulus).is_zero and (score_b % modulus).is_zero
hab = sum(weights) * common_second
determinant = (haa*hbb-hab*hab) % modulus
assert [int(determinant.nth(i)) % PRIME for i in range(17)] == [
    12, 21, 1, 10, 12, 14, 0, 22, 2, 17, 22, 5, 15, 11, 15, 14, 7
]
degree = 3**6
affine_group_order = degree * prod(degree - 3**j for j in range(6))
assert degree == TRIALS * (5*TRIALS - 9) // 2
assert affine_group_order % 17 != 0
print("m=18: órbita residual de 17 puntos, dos scores nulos y jacobiano invertible.")
