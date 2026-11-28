"""Controles exactos del cambio de escala y controles numéricos de ramas complejas."""
import sympy as sp
from mpmath import mp


def comprobar_identidades():
    theta, L, eta, t = sp.symbols("theta L eta t", nonzero=True)
    b = 1-theta
    q = t*L-1-t
    qp = t*L-1
    H = (1-2*theta-theta*qp)*q**2 + b*(2*t*q-t**2*qp)
    Q = L-1-eta
    phi = (b*eta-theta*L)*Q**2 + b*(2*eta*Q-L+eta)
    assert sp.cancel(H/t**3-phi.subs(eta, 1/t)) == 0
    h = sp.symbols("h", positive=True)
    tau_theta = 1/(1+h**2)
    centro = 1+sp.I*h
    en_centro = {theta: tau_theta, L: centro, eta: 0}
    assert sp.cancel(phi.subs(en_centro)) == 0
    derivada_v = L*sp.diff(phi, L)
    assert sp.cancel(derivada_v.subs(en_centro) + 2*tau_theta*centro**2*(centro-1)) == 0
    C = 1-2*theta-theta*(L-1)+b/(L-1)
    valor = sp.cancel(C.subs(en_centro))
    assert sp.simplify(valor*sp.conjugate(valor)) == 1

    qt = sp.exp(t)-1-t
    media = -theta*qt+(1-2*theta)*t+b*t**2/qt
    serie = sp.series(media, t, 0, 2).removeO()
    assert sp.expand(serie-(2*b-(4*theta-1)*t/3)) == 0
    print("Identidad del score reescalado, cero simple, módulo de C y frontera verificados.")


def comprobar_ejemplos():
    mp.dps = 75
    filas = {
        5: ("3.853669", "-32.070509", "-32.069642", "-3.846210"),
        10: ("4.516832", "-63.539700", "-63.539430", "-4.512977"),
        20: ("5.194930", "-126.404441", "-126.404362", "-5.192971"),
    }
    for theta in (mp.mpf(1)/2, mp.mpf(2)/3, mp.mpf(9)/10):
        b = 1-theta
        l0 = 1+mp.j*mp.sqrt(b/theta)

        def f(t):
            q = mp.expm1(t)-t
            return -theta*q+(1-2*theta)*t+b*t*t/q

        for k in filas:
            tau = -mp.lambertw(-1/l0, k)
            t = mp.findroot(lambda z: mp.diff(f, z), tau)
            mu = f(t)
            assert abs(mp.diff(f,t)) < mp.mpf("1e-60")
            assert abs(mp.diff(f,t,2)) > mp.mpf("1e-6")
            assert abs(mp.diff(lambda z: f(z)/mp.expm1(z), t)) > mp.mpf("1e-6")
            assert abs(mp.diff(lambda z: mp.exp(-z), t)) > mp.mpf("1e-6")
            if theta == mp.mpf(1)/2:
                obtenido = (t.real, t.imag, mu.real, mu.imag)
                for x, referencia in zip(obtenido, filas[k]):
                    assert abs(x-mp.mpf(referencia)) <= mp.mpf("0.0000005"), (k, x, referencia)
    print("Nueve puntos críticos numéricos y los doce decimales tabulados al redondeo verificados.")


if __name__ == "__main__":
    comprobar_identidades()
    comprobar_ejemplos()
