"""Verifica dos eliminaciones independientes y contrasta las fronteras con Sturm."""
from itertools import combinations_with_replacement
from pathlib import Path
import sys

import sympy as sp

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "principal"))
from verificar_beta_binomial import N, datos, h, polinomios, s, t, u


def perfil_frobenius(coeficientes, primo):
    """Obtiene grados irreducibles con enteros Python, sin llamar a SymPy."""
    from itertools import zip_longest

    def reducir(coefs):
        resultado = [c % primo for c in coefs]
        while resultado and resultado[-1] == 0:
            resultado.pop()
        return resultado

    def restar(poly, otro):
        return reducir(a-b for a, b in zip_longest(poly, otro, fillvalue=0))

    def resto(poly, divisor):
        inverso = pow(divisor[-1], -1, primo)
        while len(poly) >= len(divisor):
            factor = poly[-1] * inverso % primo
            desplazamiento = len(poly) - len(divisor)
            poly = restar(poly, [0]*desplazamiento + [factor*c for c in divisor])
        return poly

    modulo = reducir(reversed(coeficientes))
    assert len(modulo) == len(coeficientes)

    def multiplicar(poly, otro):
        if not poly or not otro:
            return []
        producto = [0] * (len(poly) + len(otro) - 1)
        for i, a in enumerate(poly):
            for j, b in enumerate(otro):
                producto[i+j] += a*b
        return resto(reducir(producto), modulo)

    def frobenius(poly):
        potencia = primo
        acumulado = [1]
        while potencia:
            if potencia % 2:
                acumulado = multiplicar(acumulado, poly)
            poly = multiplicar(poly, poly)
            potencia //= 2
        return acumulado

    variable = [0, 1]
    potencia = variable
    grados = []
    for k in range(1, len(modulo)):
        potencia = frobenius(potencia)
        a, b = modulo, restar(potencia, variable)
        while b:
            a, b = b, resto(a, b)
        # X^(p^k)-X contiene una vez cada irreducible cuyo grado divide k.
        nuevos = len(a) - 1 - sum(d for d in grados if k % d == 0)
        assert nuevos >= 0 and nuevos % k == 0
        grados.extend([k] * (nuevos // k))
    assert sum(grados) == len(modulo)-1  # Se contabilizó todo el grado, sin repeticiones.
    return grados


def contrastar_grupos():
    nonica = [125580, 1661867, 8376364, 20608520, 26313868, 14880677,
              -1955936, -7277952, -3558852, -574992]
    quintica = [231, 499, -224, -1396, -1200, -300]
    for coefs, certificados in (
        (nonica, {31: [2, 7], 61: [1, 8], 67: [9]}),
        (quintica, {13: [5], 23: [2, 3]}),
    ):
        for primo, esperado in certificados.items():
            assert perfil_frobenius(coefs, primo) == esperado
    print("Cinco perfiles de Frobenius verificados con enteros de Python (S9 y S5).")





def comparar_coordenadas():
    x, y = sp.symbols("a b")
    muestra = (3, 1, 2, 5)
    masas = [sp.binomial(3, i) * sp.rf(x, i) * sp.rf(y, 3-i) / sp.rf(x+y, 3)
             for i in range(4)]
    # Derivar las masas directamente, como control de los scores acumulados.
    numeradores = [sp.cancel(sum(n * sp.diff(q, z)/q for n, q in zip(muestra, masas)))
                   .as_numer_denom()[0] for z in (x, y)]
    _, _, A, B, Q = polinomios(*datos(muestra))
    for z, otra, C in ((x, y, A), (y, x, B-A)):
        directo = sp.Poly(sp.resultant(*numeradores, otra), z, domain=sp.QQ)
        factores = [(f, k) for f, k in directo.factor_list()[1] if f.degree() == 9]
        assert len(factores) == 1 and factores[0][1] == 1
        # Norma de z - s C/B, salvo una constante no nula.
        norma = sp.Poly(sp.resultant(Q, z*B-s*C, s), z, domain=sp.QQ)
        assert norma.degree() == 9 and norma.monic() == factores[0][0].monic()
    print("Dos eliminantes cartesianos iguales a las normas desde Q(s), grado 9.")


def comprobar_frontera():
    Q = polinomios(N, t, h, u)[-1]
    assert sp.Poly(Q, s, N, t, h, u).domain == sp.ZZ
    coeficientes = sp.lambdify((N, t, h, u), sp.Poly(Q, s).all_coeffs(), "math")
    casos = [0, 0, 0]
    for total in range(1, 9):
        for marcas in combinations_with_replacement(range(4), total):
            obs = tuple(marcas.count(i) for i in range(4))
            n, exitos, intermedias, no_cero = datos(obs)
            if not intermedias:
                continue
            delta = 3*n*(exitos-intermedias)-exitos**2
            residual = sp.Poly.from_list(coeficientes(n, exitos, intermedias, no_cero),
                                         gens=s, domain=sp.QQ)
            assert residual.TC() != 0
            assert residual.count_roots(0, sp.oo) == int(delta > 0), obs
            casos[(delta > 0) - (delta < 0) + 1] += 1
    print("Sturm para N de 1 a 8, h>0. Casos por signo de Delta (-,0,+):", casos)
    return casos


if __name__ == "__main__":
    contrastar_grupos()
    comparar_coordenadas()
    comprobar_frontera()
