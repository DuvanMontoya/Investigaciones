"""Comprueba fórmulas escalares de la edición revisada usando aritmética simbólica."""
import sympy as sp


def main():
    t = sp.symbols("t", positive=True)
    p, q = sp.symbols("p q", real=True)
    log_gini = (sp.log(1+t**p)-sp.log(1+t**q))/(p-q)

    def w(j):
        return t**j/(1+t**j)

    assert sp.simplify(t*sp.diff(log_gini,t)-(p*w(p)-q*w(q))/(p-q)) == 0
    diagonal = w(p)*sp.log(t)
    assert sp.simplify(t*sp.diff(diagonal,t)-w(p)*(1+p*(1-w(p))*sp.log(t))) == 0
    # Exact counterexamples for the same-sign sectors and their duals.
    for i, j, ratio in [(2,1,sp.Rational(1,10)),(-2,-1,sp.Integer(10))]:
        assert ((i*w(i)-j*w(j))/(i-j)).subs(t,ratio) < 0

    u, g, d = sp.symbols("u g d")
    profile = sp.exp(g*u**2 + d*u**4).series(u,0,6).removeO()
    assert sp.expand(profile).coeff(u,2) == g
    assert sp.expand(profile).coeff(u,4) == d+g**2/2
    quadratic = sp.log(sp.cosh(2*u))/2
    assert sp.diff(quadratic,u,2).subs(u,0) == 2
    for mass in [sp.S.Zero, sp.Rational(1,3), sp.S.Half]:
        # Symmetric probability on {0, 1/2, 1}, endpoint masses = mass.
        eta = sp.log(1-2*mass+2*mass*sp.cosh(u))
        assert sp.diff(eta,u,2).subs(u,0) == 2*mass
        scaled_mean = mass*(1+t)+(1-2*mass)*sp.sqrt(t)
        assert sp.limit(scaled_mean,t,0,dir="+") == mass
    print("Derivadas de Gini, curvaturas y límites integrales verificados.")


if __name__ == "__main__":
    main()
