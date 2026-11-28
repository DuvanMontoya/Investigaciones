"""Contrasta la evolución de Fourier con los puntos medios calculados lado a lado."""
import cmath
import math
import random
from fractions import Fraction


def midpoint(vertices):
    return [(a+b)/2 for a, b in zip(vertices, vertices[1:] + vertices[:1])]


def area(vertices):
    return sum((a.conjugate()*b).imag for a, b in
               zip(vertices, vertices[1:] + vertices[:1]))/2


def check_orbit(vertices):
    n = len(vertices)
    omega = cmath.exp(2j*math.pi/n)
    coeff = [sum(z*omega**(-j*l) for l, z in enumerate(vertices))/n for j in range(n)]
    eigen = [(1+omega**j)/2 for j in range(n)]
    rho = math.cos(math.pi/n)
    original_norm = sum(abs(z-coeff[0])**2 for z in vertices)/n
    for k in range(1, 9):
        vertices = midpoint(vertices)
        predicted = [sum(c*lam**k*omega**(j*l) for j, (c, lam) in
                         enumerate(zip(coeff, eigen))) for l in range(n)]
        assert max(abs(a-b) for a, b in zip(vertices, predicted)) < 1e-10
        spectral_area = n/2*sum(abs(c)**2*abs(lam)**(2*k)*math.sin(2*math.pi*j/n)
                               for j, (c, lam) in enumerate(zip(coeff, eigen)))
        assert abs(area(vertices)-spectral_area) < 1e-9
        assert sum(abs(z-coeff[0])**2 for z in vertices)/n <= rho**(2*k)*original_norm+1e-10


def weighted_step(vertices, weights):
    following = vertices[1:] + vertices[:1]
    return [a+(b-a)*w for a, b, w in zip(vertices, following, weights)]


def diameter(vertices):
    return max(abs(a-b) for a in vertices for b in vertices)


def row_product(scheduled_weights):
    size = len(scheduled_weights[0])
    cols = []
    for idx in range(size):
        column = [int(idx == j) for j in range(size)]
        for weights in scheduled_weights:
            column = weighted_step(column, weights)
        cols.append(column)
    return list(zip(*cols))


def overlap(a, b):
    return sum(min(x, y) for x, y in zip(a, b))


def check_weighted_blocks(n, rng):
    eta = Fraction(1, 5)
    block = n//2
    bound = (2*block+2-n)*eta**block
    candidates = [eta, Fraction(1, 3), Fraction(1, 2), 1-eta]
    for _ in range(4):
        schedule = [[rng.choice(candidates) for _ in range(n)] for _ in range(block)]
        rows = row_product(schedule)
        assert min(overlap(u, v) for u in rows for v in rows) >= bound
        if block > 1:
            short = row_product(schedule[:-1])
            assert overlap(short[0], short[block]) == 0

    # El bloque constante alcanza la cota con dos filas a distancia b.
    rows = row_product([[eta]*n]*block)
    assert overlap(rows[0], rows[block]) == bound
    witness = [int(x > y) for x, y in zip(rows[0], rows[block])]
    for _ in range(block):
        witness = weighted_step(witness, [eta]*n)
    assert max(witness)-min(witness) == 1-bound

    weights = [rng.choice(candidates) for _ in range(n)]
    coordinates = list(range(n))
    inverse = [1/w for w in weights]
    initial_sum = sum(v*w for v, w in zip(coordinates, inverse))
    target = initial_sum/sum(inverse)
    for _ in range(2*block):
        coordinates = weighted_step(coordinates, weights)
        assert sum(v*w for v, w in zip(coordinates, inverse)) == initial_sum
        assert min(coordinates) <= target <= max(coordinates)


def check_triangular_area():
    from itertools import product
    from math import prod

    def signed_double_area(vertices):
        return sum(x*v-y*u for (x, y), (u, v) in
                   zip(vertices, vertices[1:] + vertices[:1]))

    vertices = [(Fraction(0), Fraction(0)), (Fraction(3), Fraction(1)),
                (Fraction(1), Fraction(3))]
    for weights in product([0, Fraction(1, 4), Fraction(1, 2), Fraction(3, 4), 1], repeat=3):
        xs, ys = map(list, zip(*vertices))
        new_vertices = list(zip(weighted_step(xs, weights), weighted_step(ys, weights)))
        factor = prod(weights)+prod(1-w for w in weights)
        assert signed_double_area(new_vertices) == factor*signed_double_area(vertices)


def check_time_weights(n, rng):
    omega = cmath.exp(2j*math.pi/n)
    vertices = [complex(rng.randint(-3, 3), rng.randint(-3, 3)) for _ in range(n)]
    coeff = [sum(z*omega**(-j*l) for l, z in enumerate(vertices))/n for j in range(n)]
    products = [1]*n
    regular = [omega**l for l in range(n)]
    regular_diameter = diameter(regular)
    mixing_sum = 0
    initial_norm = math.sqrt(sum(abs(z-coeff[0])**2 for z in vertices)/n)
    for k in range(1, 21):
        # La suma de las fracciones positivas está acotada por 1/4.
        small_weight = 2**(-k-2)
        weight = small_weight if k % 2 == 0 else 1-small_weight
        vertices = weighted_step(vertices, [weight]*n)
        regular = weighted_step(regular, [weight]*n)
        mixing_sum += weight*(1-weight)
        products = [p*(1-weight+weight*omega**j) for j, p in enumerate(products)]
        predicted = [sum(c*p*omega**(j*l) for j, (c, p) in enumerate(zip(coeff, products)))
                     for l in range(n)]
        assert max(abs(a-b) for a, b in zip(vertices, predicted)) < 1e-10
        signed = n/2*sum(abs(c*p)**2*math.sin(2*math.pi*j/n)
                         for j, (c, p) in enumerate(zip(coeff, products)))
        assert abs(area(vertices)-signed) < 1e-9
        current_norm = math.sqrt(sum(abs(z-coeff[0])**2 for z in vertices)/n)
        assert current_norm <= initial_norm*math.exp(-2*math.sin(math.pi/n)**2*mixing_sum)+1e-10
        assert abs(diameter(regular)-abs(products[1])*regular_diameter) < 1e-10
        assert diameter(regular) > regular_diameter/2



def check_rescaled_profiles(n):
    omega = cmath.exp(2j*math.pi/n)
    fundamental = [omega**j for j in range(n)]
    first = [z+complex(1, 2)*z.conjugate() for z in fundamental]
    vertices = [z+2*root**2-root.conjugate()**2 for z, root in zip(first, fundamental)]
    factor = 1
    for k in range(360):
        weight = (0.25, 0.5, 0.6)[k % 3]
        factor *= 1-weight+weight*omega
        vertices = weighted_step(vertices, [weight]*n)
    unit = factor/abs(factor)
    expected = [unit*z+complex(1, 2)*(unit*z).conjugate() for z in fundamental]
    center = sum(vertices)/n
    assert max(abs((v-center)/abs(factor)-z) for v, z in zip(vertices, expected)) < 2e-7



def main():
    rng = random.Random(20261127)
    for n in range(3, 17):
        for _ in range(4):
            check_orbit([complex(rng.randint(-5, 5), rng.randint(-5, 5)) for _ in range(n)])
        omega = cmath.exp(2j*math.pi/n)
        regular = [omega**l for l in range(n)]
        assert abs(sum(abs(z)**2 for z in midpoint(regular))/n-math.cos(math.pi/n)**2) < 1e-12
        if n % 2 == 0:
            assert midpoint([(-1)**l for l in range(n)]) == [0]*n
        check_weighted_blocks(n, rng)
        check_time_weights(n, rng)
    for n in range(11, 17):
        check_rescaled_profiles(n)
    check_triangular_area()
    print("56 órbitas de puntos medios, 56 bloques con pesos y 125 factores triangulares comprobados.")
    print("Productos espectrales con peso variable en 14 tamaños y modos dominantes en seis.")


if __name__ == "__main__":
    main()
