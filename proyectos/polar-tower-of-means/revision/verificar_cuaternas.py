"""Certificados exactos para las cuaternas complejas y sus ciclos de período dos."""
import sympy as sp


a, s, z = sp.symbols("a s z")


def comprobar_cociente():
    phi = -(a*z**2 + 2)/(z*(2*z**2+a))
    b = -a/2
    assert sp.cancel(phi - (b*z**2-1)/(z**3-b*z)) == 0
    hesse = -(1+2*z**3)/(6*z**2)
    assert sp.cancel(-2*hesse.subs(z, -z/2) - (4-z**3)/(3*z**2)) == 0
    # En la carta finita, grado nueve más el punto en infinito dan diez puntos fijos.
    numerador, denominador = sp.fraction(sp.cancel(phi.subs(z,phi)))
    ecuacion = sp.factor(numerador-z*denominador)
    esperado = z*(z**4-1)*(z**4+a*z**2+1)
    razon = sp.cancel(ecuacion/esperado)
    assert sp.expand(razon + 4*(a*a-4)) == 0

    q = s - 4*(a*a-4)*(a+s)*(s*s-4)/(2*a*s+a*a+4)**2
    c = (a*a-12)/(2*a)
    u = sp.factor(q.subs(s,c))
    v = sp.factor(q.subs(s,u))
    assert sp.cancel(u+a-9*(a*a-4)*(a*a+12)/(8*a**3)) == 0
    assert sp.cancel(u-2-(a-6)**3*(a+2)/(8*a**3)) == 0
    den = 2*a**5*(5*a*a+108)**2
    assert sp.cancel((v-2)*den-(a-6)**5*(a+2)*(2*a*a+3*a+18)**2) == 0
    assert sp.cancel(v.subs(a,-a)+v) == 0
    assert sp.gcd(*sp.fraction(v)) == 1
    j = 16*(a*a+12)**3/(a*a-4)**2
    primitivos = (5*a*a+108)*(2*a*a+3*a+18)*(2*a*a-3*a+18)
    assert sp.cancel((5*j+108)*(a*a-4)**2-4*primitivos) == 0
    assert sp.gcd(primitivos, sp.diff(primitivos,a)) == 1
    assert sp.gcd(primitivos, a*(a*a-4)*(a*a-36)) == 1

    assert sp.cancel(q.subs(s,-a)+a) == 0
    assert sp.cancel(q.diff(s).subs(s,-a)+3) == 0
    # Contraste de la derivada respecto al parámetro por la fracción iterada,
    # independientemente de la recurrencia local de la demostración.
    minimo = sp.Poly(a*a+12,a,domain=sp.QQ)
    for n, iterado in ((1,u),(2,v)):
        error = sp.cancel(iterado.diff(a) - (3*(-3)**(n-1)-1))
        num, den = map(lambda x: sp.Poly(x,a,domain=sp.QQ),sp.fraction(error))
        assert (num % minimo).is_zero and not (den % minimo).is_zero


def comprobar_levantamiento(parametro, campo):
    """Itera [X:Y] módulo el wronskiano en Q(sqrt(-15))[z], sin usar Q_a."""
    def poli(expresion):
        return sp.Poly(expresion,z,domain=campo)

    alfa = campo.from_sympy(parametro)
    criticos = poli(2*parametro*z**4+(12-parametro**2)*z**2+2*parametro).monic()
    x,y = poli(z),poli(1)
    assert criticos.gcd(criticos.diff()).degree() == 0
    for n in range(3):
        rama = (x*y*(x**4-y**4)) % criticos
        if n < 2:
            assert rama.gcd(criticos).degree() == 0
        else:
            assert rama.is_zero
            break
        x2,y2 = x*x,y*y
        siguiente_x = -(x2*y).mul_ground(alfa)-2*y2*y
        siguiente_y = 2*x2*x+(x*y2).mul_ground(alfa)
        x, y = siguiente_x % criticos, siguiente_y % criticos
        assert x.gcd(y).gcd(criticos).degree() == 0


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Ejecute sin -O para activar los controles")
    comprobar_cociente()
    raiz=sp.sqrt(-15)
    campo=sp.QQ.algebraic_field(raiz)
    parametros=[signo*6*raiz/5 for signo in (-1,1)]
    parametros += [(u*3+v*3*raiz)/4 for u in (-1,1) for v in (-1,1)]
    for parametro in parametros:
        comprobar_levantamiento(parametro, campo)
    print("Seis parámetros, cuatro críticos simples por parámetro y entrada exacta en dos pasos.")
    print("Comprobados la clase j=-108/5, los tres ciclos y las derivadas en la clase tetraédrica.")
