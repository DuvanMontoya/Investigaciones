"""Pruebas exactas del estimador pareado y de la sensibilidad al tiempo de encuentro."""
from fractions import Fraction
from math import log

import mpmath as mp
import numpy as np
from itertools import product

import sympy as sp


def check_energy():
    for n in range(2, 9):
        total_u = total_v = 0
        for sample in product((-1, 1), repeat=n):
            off = diag = 0
            for i, x in enumerate(sample):
                for j, z in enumerate(sample):
                    k = 2*abs(x+z) - 2*abs(x-z)
                    if i == j:
                        diag += k
                    else:
                        off += k
            total_u += Fraction(off, n*(n-1))
            total_v += Fraction(off+diag, n*n)
        assert total_u == 0
        assert total_v/2**n == Fraction(4, n)


def check_event():
    r, t = sp.symbols("r t", positive=True)
    phase = t/r**sp.Rational(3, 2)
    state = sp.Matrix([r*sp.cos(phase), r*sp.sin(phase)])
    t_event = sp.pi*r**sp.Rational(3, 2)
    at_event = {t: sp.pi, r: 1}
    partial = state.diff(r).subs(at_event)
    velocity = state.diff(t).subs(at_event)
    dt = -partial[1]/velocity[1]
    assert dt == t_event.diff(r).subs(r, 1) == 3*sp.pi/2
    assert partial + velocity*dt == state.subs(t, t_event).diff(r).subs(r, 1)
    assert partial + velocity*dt == sp.Matrix([-1, 0])


def check_event_hessian():
    r, b, t = sp.symbols("r b t", positive=True)
    phase = t/r**sp.Rational(3, 2)
    state = sp.Matrix([r*sp.cos(phase), r*sp.sin(phase)])
    section = state[1]-b
    observed = state
    params = (r, b)
    event = r**sp.Rational(3, 2)*(sp.pi-sp.asin(b/r))
    assert sp.simplify(section.subs(t, event)) == 0
    cases = [(5, 3), (13, 5), (17, 8)]
    for radius, height in cases:
        point = {r: radius, b: height, t: event.subs({r: radius, b: height})}

        def at(expr, *variables):
            return sp.simplify(sp.diff(expr, *variables).subs(point))

        transverse = at(section, t)
        assert sp.simplify(transverse+sp.sqrt(radius**2-height**2)/radius**sp.Rational(3, 2)) == 0
        first = {a: -at(section, a)/transverse for a in params}
        for a, c in product(params, repeat=2):
            mixed = -(at(section, a, c)+at(section, t, a)*first[c]
                      +at(section, t, c)*first[a]+at(section, t, t)*first[a]*first[c])/transverse
            assert sp.simplify(mixed-at(event, a, c)) == 0
            output = at(observed, a, c)+at(observed, t, a)*first[c]
            output += at(observed, t, c)*first[a]+at(observed, t, t)*first[a]*first[c]
            output += at(observed, t)*mixed
            fitted = sp.Matrix([-sp.sqrt(r**2-b**2), b])
            assert sp.simplify(output-at(fitted, a, c)) == sp.zeros(2, 1)

    x, y, z = sp.symbols("x y z", real=True)
    gravity_point = sp.Matrix([x, y, z])
    force = -gravity_point/gravity_point.norm()**3
    inputs = sp.eye(3)
    test_point = sp.Matrix([2, -3, 6])
    subs = dict(zip(gravity_point, test_point))
    distance = test_point.norm()
    for i, j in product(range(3), repeat=2):
        a, c = inputs[:, i], inputs[:, j]
        expected = 3*(a*test_point.dot(c)+c*test_point.dot(a)+test_point*a.dot(c))/distance**5
        expected -= 15*test_point*test_point.dot(a)*test_point.dot(c)/distance**7
        assert force.diff(gravity_point[i], gravity_point[j]).subs(subs)-expected == sp.zeros(3, 1)


def check_local_error():
    with mp.workdps(60):
        b, r = mp.mpf(1), mp.mpf("1.01")
        h = mp.sqrt(r*r-b*b)
        center = -h
        first = -r/h
        second = b*b/h**3
        linear_errors, quadratic_errors = [], []
        for eps in (mp.mpf("0.001"), mp.mpf("0.0005"), mp.mpf("0.00025")):
            directions = (-1, 1)
            exact = [-mp.sqrt((r+eps*d)**2-b*b) for d in directions]
            linear = [center+eps*d*first for d in directions]
            quadratic = [y+eps**2*second/2 for y in linear]
            errors = lambda model: mp.fsum(abs(x-y) for x, y in zip(exact, model))/2
            linear_errors.append(errors(linear))
            quadratic_errors.append(errors(quadratic))
            assert abs(mp.fsum(exact)/2-center-eps**2*second/2) < quadratic_errors[-1]
        for coarse, fine in zip(linear_errors, linear_errors[1:]):
            assert 4 < coarse/fine < mp.mpf("4.02")
        for coarse, fine in zip(quadratic_errors, quadratic_errors[1:]):
            assert 8 < coarse/fine < mp.mpf("8.04")


def check_moving_basis():
    direction = np.array([0.5, np.sqrt(3)/2, 0])
    impact = np.array([np.sqrt(3)/2, -0.5, 0])
    pole = np.array([0.0, 0.0, 1.0])

    def coord(system_direction, system_impact):
        raw = np.cross(system_direction, pole)
        tangent = raw/np.linalg.norm(raw)
        radius = np.cross(system_direction, tangent)
        return np.array([system_impact @ tangent, system_impact @ radius])

    def rotate(vector, axis, angle):
        return (np.cos(angle)*vector+np.sin(angle)*np.cross(axis, vector)
                +(1-np.cos(angle))*axis*(axis @ vector))

    raw = np.cross(direction, pole)
    tangent = raw/np.linalg.norm(raw)
    radius = np.cross(direction, tangent)
    axes = np.array([[1, 0, 0], [0, 1, 0], [1, -2, 3]])
    for axis in axes/np.linalg.norm(axes, axis=1, keepdims=True):
        ds, db = np.cross(axis, direction), np.cross(axis, impact)
        dt = (np.eye(3)-np.outer(tangent, tangent)) @ np.cross(ds, pole)/np.linalg.norm(raw)
        dr = np.cross(ds, tangent)+np.cross(direction, dt)
        expected = np.array([db @ tangent+impact @ dt, db @ radius+impact @ dr])
        h = 1e-5
        plus = coord(rotate(direction, axis, h), rotate(impact, axis, h))
        minus = coord(rotate(direction, axis, -h), rotate(impact, axis, -h))
        np.testing.assert_allclose((plus-minus)/(2*h), expected, atol=2e-10)

def check_hyperbola():
    root = sp.sqrt(3)
    direction = sp.Matrix([1, root, 0])/2
    pole = sp.Matrix([0, 0, 1])
    tangent = direction.cross(pole)
    transverse = direction.cross(tangent)
    def rotated(v):
        # Rodrigues around the incoming asymptote with cos=3/5, sin=4/5.
        return (3*v+4*direction.cross(v)+2*direction*direction.dot(v))/5

    for cosine, sine in ((sp.S.One,0), (sp.Rational(3,5),sp.Rational(4,5)),
                         (sp.Rational(3,5),-sp.Rational(4,5))):
        r = rotated(3*sp.Matrix([cosine,sine,0])/(1+2*cosine))
        v = rotated(sp.Matrix([-sine,2+cosine,0])/root)
        h = r.cross(v)
        e = sp.simplify(v.cross(h)-r/r.norm())
        p = e/e.norm()
        q = sp.simplify(h/h.norm()).cross(p)
        incoming = sp.simplify((p+sp.sqrt(e.dot(e)-1)*q)/e.norm())
        speed = sp.simplify(sp.sqrt(v.dot(v)-2/r.norm()))
        assert incoming == direction and speed == 1
        impact = sp.simplify(incoming.cross(h)/speed)
        assert sp.simplify(impact.dot(tangent)-3*root/5) == 0
        assert sp.simplify(impact.dot(transverse)-4*root/5) == 0
    radius = sp.symbols("radius", positive=True)
    b = radius*sp.sqrt(1+2/radius)
    assert sp.simplify(b.diff(radius).subs(radius,1)-2/root) == 0


def check_chain_bias():
    def weighted_paths(n):
        for path in product((-1,1), repeat=n):
            probability = Fraction(1,2)
            for a,b in zip(path,path[1:]):
                probability *= Fraction(3 if a==b else 1,4)
            yield path, probability
    for n in range(2,9):
        actual = sum(prob * Fraction(sum(4*x*y for i,x in enumerate(path)
                                     for j,y in enumerate(path) if i!=j),n*(n-1))
                     for path,prob in weighted_paths(n))
        predicted = Fraction(8,n*(n-1))*sum((n-h)*Fraction(1,2)**h for h in range(1,n))
        assert actual == predicted
        if n == 4:
            assert actual == Fraction(17,12)
    for n,m in ((2,3),(3,4),(4,4)):
        mean = sum(p*q*Fraction(4*sum(u)*sum(v),n*m)
                   for u,p in weighted_paths(n) for v,q in weighted_paths(m))
        assert mean == 0


def check_ellipses():
    # In two dimensions the three CDFs have elementary inverses.
    known = -2*log(.05)
    internal = 8.1*(1-.05**(2/7))
    predictive = 9.9*(.05**(-.25)-1)
    assert tuple(round(q,4) for q in (known,internal,predictive)) == (5.9915,4.6584,11.0360)
    miscoverage = 1-(1+known/9.9)**(-4)
    assert round(miscoverage,5) == .84938
    generator = np.random.default_rng(17329)
    values = generator.standard_normal((24000,11,2))
    train = values[:,:10,:]
    centered = values-train.mean(axis=1, keepdims=True)
    scatter = centered[:,:10,:].transpose(0,2,1) @ centered[:,:10,:] / 9
    inverse = np.linalg.inv(scatter)
    distances = np.einsum("nki,nij,nkj->nk",centered,inverse,centered)
    np.testing.assert_allclose(distances[:,:10].sum(axis=1),18,atol=1e-11)
    for column,threshold,target in ((0,internal,.95),(10,predictive,.95),(10,known,miscoverage)):
        assert abs(np.mean(distances[:,column] <= threshold)-target) < .009


def check_interaction():
    # A distribution is its exact probability of one on the support {0,1}.
    def d2(p,q):
        cross = p*(1-q)+(1-p)*q
        return 2*cross-2*p*(1-p)-2*q*(1-q)
    grid = tuple(Fraction(k,3) for k in range(4))
    for a,b,c,d in product(grid,repeat=4):
        interaction = 4*d2((a+d)/2,(b+c)/2)
        sides = d2(a,b)+d2(a,c)+d2(d,b)+d2(d,c)
        assert interaction == sides-d2(a,d)-d2(b,c)
        assert (interaction == 0) == (b-a == d-c)


if __name__ == "__main__":
    check_energy()
    check_event()
    check_event_hessian()
    check_local_error()
    check_moving_basis()
    check_hyperbola()
    check_chain_bias()
    check_ellipses()
    check_interaction()
    print("Hessianos de encuentro y gravedad, órdenes del error y base móvil comprobados.")
    print("Derivadas orbitales, plano hiperbólico, distancias entre cadenas y elipses verificadas.")
