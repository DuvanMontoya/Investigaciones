from fractions import Fraction
from itertools import product

import math
import numpy as np

h,d = 12.0,100.0
for raw in ([1,0,0],[1,2,3],[-4,1,2]):
    u = np.array(raw)/np.linalg.norm(raw)
    p = np.r_[np.array([20.,30.,-4.]),np.array([20.,30.,-4.])+d*u]
    for normalized in (False,True):
        def tip(x):
            v = x[3:]-x[:3]
            return x[:3]-h*v/(np.linalg.norm(v) if normalized else d)
        proj = np.eye(3)-np.outer(u,u) if normalized else np.eye(3)
        jac = np.hstack((np.eye(3)+h/d*proj,-h/d*proj))
        delta = 1e-4
        numeric = np.column_stack([(tip(p+delta*e)-tip(p-delta*e))/(2*delta) for e in np.eye(6)])
        np.testing.assert_allclose(numeric,jac,atol=2e-9)
        np.testing.assert_allclose(jac[:,:3]+jac[:,3:],np.eye(3),atol=1e-12)
        variance = u @ jac @ jac.T @ u
        assert math.isclose(variance,1 if normalized else (1+h/d)**2+(h/d)**2)
assert math.ceil(math.log(.05)/math.log(.95)) == 59
print("Seis jacobianos comprobados en tres orientaciones y umbral de Wilks reproducido.")



def check_angular_bound():
    u = np.array([1., 0., 0.])
    projection = np.eye(3)-np.outer(u, u)
    p1 = np.array([3., 4., -1.])
    p2 = p1+d*u
    original = p1-h*u
    eps = 1.
    rng = np.random.default_rng(2126)
    alpha = eps/d
    cos_max = math.sqrt(1-alpha**2)
    # La última perturbación toca la recta tangente a la esfera.
    displacements = rng.normal(size=(200, 3))
    displacements *= (eps*rng.random(200)/np.linalg.norm(displacements, axis=1))[:, None]
    tangent_shift = d*cos_max*np.array([cos_max, alpha, 0.])-d*u
    for differential in np.vstack([displacements, tangent_shift]):
        e1 = rng.normal(size=3)*0.2
        e2 = e1+differential
        observed = (p2+e2)-(p1+e1)
        axis = observed/np.linalg.norm(observed)
        tip = p1+e1-h*axis
        angular = tip-original-e1
        assert np.linalg.norm(differential) <= eps+1e-12
        assert 0 <= float(u @ angular)+1e-12 <= h*(1-cos_max)+2e-12
        assert np.linalg.norm(projection @ angular) <= h*alpha+1e-12
        assert math.isclose(u @ angular, h*np.linalg.norm(axis-u)**2/2, abs_tol=1e-13)
    assert math.isclose(u @ angular, h*(1-cos_max), abs_tol=1e-13)
    assert math.isclose(np.linalg.norm(projection @ angular), h*alpha, abs_tol=1e-13)


def check_asynchronous_stereo():
    f = Fraction
    baseline, depth, speed, tolerance = map(f, (300, 1000, 1500, "0.3"))
    for x, dx, dz in product((-130, 20), (f("-0.3"), f("0.3"), f("1.5")), (-2, 3)):
        left = f(x)/depth
        right = (x+dx-baseline)/(depth+dz)
        solution = baseline/(left-right)
        exact = baseline*(depth+dz)/(baseline-dx+left*dz)
        assert solution == exact
    shift = speed*f("0.0002")
    assert shift == f("0.3")
    assert depth*shift/(baseline-shift) == f(1000, 999)
    allowed = baseline*tolerance/(speed*(depth+tolerance))
    assert f("0.0000599") < allowed < f("0.000060")
    for sign in (-1, 1):
        delta = sign*speed*allowed
        error = abs(depth*delta/(baseline-delta))
        assert error <= tolerance
        if sign > 0:
            assert error == tolerance
    return allowed


def check_tolerance_limits():
    def failure(n, k):
        return Fraction(sum(math.comb(n, j)*19**(n-j) for j in range(k+1)), 20**n)

    false_coverage = Fraction(1, 20)
    for k, n in enumerate((59, 93, 124)):
        assert failure(n, k) <= false_coverage < failure(n-1, k)
    assert round(float(100*(1-failure(63, 0))), 2) == 96.05
    assert 9*failure(102, 0) <= false_coverage < 9*failure(101, 0)


check_angular_bound()
check_asynchronous_stereo()
check_tolerance_limits()
print("Cota angular alcanzada, doce triangulaciones con desfase y tolerancias exactas comprobadas.")
