"""Reproduce los coeficientes y dos intervalos del artículo con aritmética exacta."""
from fractions import Fraction as Fr
from math import floor, ceil
import sympy as sp


def producto(a, b, longitud):
    return [sum(a[j]*b[i-j] for j in range(i+1)) for i in range(longitud)]


def coeficientes(p, orden):
    """Coeficientes de H por inversión de Lagrange. p es un racional positivo."""
    if not 0 < p <= 1 or orden < 1:
        raise ValueError("Se requiere 0 < p ≤ 1 y orden positivo")
    unidad = [Fr(1)] + [Fr(0)]*orden
    binomiales = [Fr(1)]
    for k in range(1, orden+1):
        binomiales.append(binomiales[-1]*(p+k-1)/k)
    phi = [p/2] + [(p*binomiales[j]+(p+2)*binomiales[j-1])/2 for j in range(1, orden+1)]
    l = [sum(binomiales[j::-2]) for j in range(orden+1)]
    derivada_l = [(j+1)*l[j+1] for j in range(orden)]
    h = [Fr(0), Fr(1)]
    potencia = unidad
    for n in range(2, orden+1):
        potencia = producto(potencia, phi, orden)
        k = n-2
        h.append(sum(derivada_l[j]*potencia[k-j] for j in range(k+1)) / (n*(n-1)))
    return h


def evaluar(coef, t):
    resultado = Fr(0)
    for c in reversed(coef):
        resultado = resultado*t+c
    return resultado


def intervalo_texto(lo, hi, cifras=10):
    escala = 10**cifras
    def formato(k):
        return f"{k//escala}.{k%escala:0{cifras}d}"
    return f"[{formato(floor(lo*escala))}, {formato(ceil(hi*escala))}]"


def ejemplos():
    p, A, B, b = Fr(1), Fr(1,9), Fr(4,27), Fr(2,9)
    h = coeficientes(p, 8)
    inferior = A+(1-A)*evaluar(h,B)
    resto = (B/b)**9*(Fr(1,4)-evaluar(h,b))
    superior = inferior+(1-A)*resto
    assert inferior <= Fr(1,4) <= superior
    assert max(A/(1-B)**2, B/(1-Fr(1,3))) < inferior
    assert Fr(1,10)+Fr(1,6)-Fr(1,60)==Fr(1,4)
    print("p = 1, N = 8:", intervalo_texto(inferior, superior), "valor exacto 1/4")

    A, B, n = Fr(1,4), Fr(1,10), 18
    p_min = Fr(707106781186, 10**12)
    p_max = p_min + Fr(1,10**12)
    assert p_min**2 < Fr(1,2) < p_max**2
    # Cada coeficiente h_n es creciente o constante en p. Para todo p ≤ 1,
    # b ≥ G_p(1/3) ≥ 2/9; la masa total H(b) es a lo sumo uno.
    inferior = A+(1-A)*evaluar(coeficientes(p_min,n),B)
    superior = A+(1-A)*(evaluar(coeficientes(p_max,n),B)+(9*B/2)**(n+1))
    assert superior-inferior < Fr(1,10**6)
    assert inferior > max(A/(1-B)**2, B/(1-Fr(1,2)))
    print("p = 1/√2, N = 18:",intervalo_texto(inferior,superior))


def identidades():
    for p in [Fr(1), Fr(1,2), Fr(2,3), Fr(1,7), Fr(17,20)]:
        h = coeficientes(p, 8)
        assert h[1:5] == [1, p*p/4, p*p*(p*p+p+2)/8,
                           p*p*(4*p**4+9*p**3+20*p*p+12*p+12)/48]
        assert all(c > 0 for c in h[1:])
        # Comprueba coeficiente a coeficiente la ecuación diferencial no lineal.
        d = [n*c for n,c in enumerate(h)]
        t = [c-b for c,b in zip(d,h)]
        uno_t = t.copy()
        uno_t[0] += 1
        v = [2*u-(p+2)*c for u,c in zip(uno_t,d)]
        n = len(h)
        lhs = producto(producto(d,d,n),uno_t,n)
        rhs = producto(t,producto(v,v,n),n)
        assert [p*p*c for c in lhs] == rhs
    p,x=sp.symbols("p x",positive=True)
    den=p+(p+2)*x
    j=x*(2-(p+2)*x)/((1-x)*den)
    d=2*x/((1-x*x)*den)
    t=sp.factor(d-j)
    assert sp.cancel(t-x*x/(1-x*x)) == 0
    assert sp.cancel(p*p*d*d*(1+t)-t*(2*(1+t)-(p+2)*d)**2) == 0
    assert sp.cancel(j.subs(x,1/(p+2))-1/(1+p)**2) == 0
    # y=(1-x)^p; derivar por la regla de la cadena conserva el cálculo racional.
    y = sp.Symbol("y", positive=True)
    g=2*x*y/den
    g_prima=2*p*y*(1+x)*(1-(p+2)*x)/((1-x)*den**2)
    assert sp.cancel(g.diff(x)-p*y*g.diff(y)/(1-x)-g_prima)==0
    l=1/(y*(1-x*x))
    assert sp.cancel(j.diff(x)-l*g_prima)==0


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Ejecute sin -O para activar los controles")
    identidades()
    ejemplos()
    print("Verificadas las identidades de la rama estacionaria y cinco series racionales.")
