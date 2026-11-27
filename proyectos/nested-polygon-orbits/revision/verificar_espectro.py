"""Contrasta la evolución de Fourier con los puntos medios calculados lado a lado."""
import cmath
import math
import random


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
    print("56 polígonos, ocho iteraciones por polígono y modos extremos verificados.")


if __name__ == "__main__":
    main()
