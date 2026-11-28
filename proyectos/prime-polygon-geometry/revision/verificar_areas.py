"""Contrasta la expansión con triángulos inscritos en la parametrización por soporte."""
import mpmath as mp


def value(modes, angle):
    return sum(a*mp.cos(m*angle)+b*mp.sin(m*angle) for m, a, b in modes)


def derivative(modes, angle):
    return sum(m*(-a*mp.sin(m*angle)+b*mp.cos(m*angle)) for m, a, b in modes)


def area_ratio(modes, eps, phase):
    alpha = 2*mp.pi/3
    points = []
    for j in range(3):
        angle = phase+j*alpha
        force = 2*derivative(modes, angle) + mp.cot(alpha)*(
            value(modes, angle-alpha)-value(modes, angle+alpha)
        )
        # El ángulo polar es la normal más eps*f' a primer orden.
        normal = angle+eps*(force/3-derivative(modes, angle))
        h = 1+eps*value(modes, normal)
        hp = eps*derivative(modes, normal)
        points.append((h+1j*hp)*mp.exp(1j*normal))
    polygon = sum((points[i].conjugate()*points[(i+1)%3]).imag for i in range(3))/2
    area_term = sum(mp.mpf(1-m*m)*(a*a+b*b)/2 for m, a, b in modes)
    body = mp.pi*(1+eps**2*area_term)
    return polygon/body / (3*mp.sin(alpha)/(2*mp.pi))


def quadratic_ratio(modes, phase):
    eps = mp.mpf("1e-12")
    return (area_ratio(modes, eps, phase)+area_ratio(modes, -eps, phase)-2)/(2*eps**2)


def diagonal_mean(modes):
    return sum(
        (-mp.mpf(3)/4+(m+mp.mpf(1 if m % 3 == 1 else -1)/2)**2/3)*(a*a+b*b)
        for m, a, b in modes
    )


if __name__ == "__main__":
    mp.mp.dps = 70
    tolerance = mp.mpf("1e-10")
    phases = [mp.mpf(0), mp.mpf("0.13"), mp.mpf("0.71"), mp.pi/12]
    for frequency, expected in ((2, 0), (4, 6), (8, 18), (16, 90), (32, 330), (64, 1386)):
        for phase in phases[:3]:
            assert abs(quadratic_ratio([(frequency, 1, 0)], phase)-expected) < tolerance

    for a, b in ((1, 1), (3, -2), (-2, 3), (0, 1)):
        for phase in phases:
            expected = 6*a*a+18*b*b+9*a*b*mp.cos(12*phase)
            assert abs(quadratic_ratio([(4, a, 0), (8, b, 0)], phase)-expected) < tolerance
    for phase in phases:
        assert abs(quadratic_ratio([(1, 3, -1), (2, 1, 2)], phase)) < tolerance

    # Para trigonométricas de grado d, más de 2d fases uniformes
    # aíslan exactamente su media de segundo orden.
    for modes in ([(1, 1, 2), (4, -2, 3), (5, 1, -1), (8, 2, 1)],
                  [(2, 1, -3), (4, 2, 1), (8, -1, 1), (16, 1, 2)],
                  [(4, 1, 1), (10, 2, -1), (13, 2, 1)]):
        count = 2*max(m for m, _, _ in modes)+1
        observed = mp.fsum(quadratic_ratio(modes, 2*mp.pi*j/count) for j in range(count))/count
        assert abs(observed-diagonal_mean(modes)) < tolerance

    assert abs(quadratic_ratio([(4, 1, 0), (8, 1, 0)], 0)-33) < tolerance
    assert abs(quadratic_ratio([(4, mp.sqrt(mp.mpf(11)/2), 0)], 0)-33) < tolerance
    print("Modos puros, acoplamiento, núcleo de orden dos y medias de tres mezclas comprobados.")
