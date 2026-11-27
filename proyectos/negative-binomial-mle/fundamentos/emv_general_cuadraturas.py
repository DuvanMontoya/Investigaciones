#!/usr/bin/env python3
"""Reproductor numérico de la construcción integral general del manuscrito.

Dependencias: mpmath y sympy. No es aritmética de intervalos certificada.
El aislamiento de los puntos críticos usa polinomios racionales; la cuadratura
usa aproximaciones decimales de sus extremos algebraicos. La bisección solo
se ejecuta cuando se solicita --verificar y no define el contorno.

Ejemplo:
    python emv_general_cuadraturas.py 0 1 7 --dps 25 --paneles 24 --verificar
    python emv_general_cuadraturas.py --pruebas
"""
from __future__ import annotations
import argparse
import json
from collections.abc import Sequence
from typing import Any
import mpmath as mp
import sympy as sp


def estimar(datos: Sequence[int], dps: int = 25, paneles: int = 24,
            verificar: bool = False) -> dict[str, Any]:
    """Evalúa todos los candidatos y el límite de Poisson a precisión finita.

    Los parámetros de cuadratura permiten reproducir pruebas de sensibilidad.
    Para mayor seguridad, repetir con más dígitos y más paneles y contrastar I0.
    La complejidad algebraica crece con el máximo observado.
    """
    if not datos or any(isinstance(x, bool) or not isinstance(x, int) or x < 0 for x in datos):
        raise ValueError('Se requiere una muestra no vacía de enteros no negativos.')
    if dps < 20 or paneles < 4:
        raise ValueError('Usar al menos 20 dígitos y 4 paneles.')
    if max(datos) == 0:
        return {'datos': list(datos), 'estado': 'degenerado: r no identificable en la frontera p=1'}
    # Precisión local: no modifica la configuración global de mpmath.
    ctx = mp.mp.clone()
    ctx.dps = dps
    n, K = len(datos), max(datos)
    mu_q = sp.Rational(sum(datos), n)
    a_q = [sp.Rational(sum(x > j for x in datos), n) for j in range(K)]
    delta_q = sum(j * a_q[j] for j in range(K)) - mu_q**2 / 2
    L_q = a_q[0]**2 / (4 * mu_q)
    r = sp.Symbol('r')
    Ds = -sum(a_q[j] / (r+j)**2 for j in range(K)) + 1/r - 1/(r+mu_q)
    P = sp.Poly(sp.cancel(Ds).as_numer_denom()[0], r, domain=sp.QQ)
    eps = sp.Rational(1, 10**(dps + 8))
    aislados = sp.polys.polytools.intervals(P, eps=eps)
    def convertir(q: Any):
        return ctx.mpf(str(sp.N(q, dps + 20)))
    mu = convertir(mu_q)
    aa = [convertir(x) for x in a_q]
    def S(z):
        return sum(v / (z+j) for j, v in enumerate(aa)) - ctx.log(1+mu/z)
    def D(z):
        return -sum(v / (z+j)**2 for j, v in enumerate(aa)) + 1/z - 1/(z+mu)
    def Dp(z):
        return 2*sum(v / (z+j)**3 for j, v in enumerate(aa)) - 1/z**2 + 1/(z+mu)**2
    def B(x):
        return 2*sum(v / (x+j)**3 for j, v in enumerate(aa)) + 1/x**2 - 1/(x+mu)**2
    def Bp(x):
        return -6*sum(v / (x+j)**4 for j, v in enumerate(aa)) - 2/x**3 + 2/(x+mu)**3
    extremos = [convertir(L_q)]
    certificados_algebraicos = []
    for (lo, hi), multiplicidad in aislados:
        if hi <= L_q:
            continue
        if lo < L_q < hi:
            # Un crítico exactamente igual a L no necesita añadirse otra vez.
            if P.eval(L_q) == 0:
                continue
            raise ArithmeticError('Aislamiento insuficiente alrededor de L; aumentar --dps.')
        if (lo+hi)/2 > L_q:
            extremos.append(convertir((lo+hi)/2))
            certificados_algebraicos.append({'inferior': str(lo), 'superior': str(hi),
                                             'multiplicidad': int(multiplicidad)})
    factorial = sum(ctx.loggamma(x+1) for x in datos)
    def perfil(z):
        return n*(sum(v*ctx.log(z+j) for j, v in enumerate(aa))
                  + z*ctx.log(z/(z+mu)) + mu*ctx.log(mu/(z+mu))) - factorial
    frontera = n*(mu*ctx.log(mu)-mu)-factorial
    salida: dict[str, Any] = {
        'datos': list(datos), 'mu_exacta': str(mu_q), 'delta_exacta': str(delta_q),
        'L_exacta': str(L_q), 'grado_numerador_reducido': int(P.degree()),
        'coeficientes_P': [str(c) for c in P.all_coeffs()],
        'aislamientos_de_criticos': certificados_algebraicos,
        'dps_solicitados': dps, 'paneles': paneles, 'candidatos': [],
        'log_verosimilitud_frontera': ctx.nstr(frontera, dps),
        'advertencia': 'Evaluación numérica, no intervalo certificado ni prueba de originalidad.'
    }
    for a, b in zip(extremos[:-1], extremos[1:]):
        if S(a)*S(b) >= 0:
            continue
        signo = ctx.sign(D((a+b)/2))
        def w(x):
            return 4*(x-a)*(b-x)/(b-a)**2
        def wp(x):
            return 4*(a+b-2*x)/(b-a)**2
        def h(x):
            return signo*D(x)*w(x)/(2*B(x))
        def hp(x):
            return signo*((Dp(x)*w(x)+D(x)*wp(x))*B(x)-D(x)*w(x)*Bp(x))/(2*B(x)**2)
        def integrando(x, orden):
            z = x+ctx.j*h(x)
            return -ctx.im((z if orden else 1)*D(z)/S(z)*(1+ctx.j*hp(x)))/ctx.pi
        # La malla usa solo los extremos algebraicos; no usa una raíz de S.
        malla = [a+(b-a)*i/paneles for i in range(paneles+1)]
        I0 = ctx.quad(lambda x: integrando(x, 0), malla)
        I1 = ctx.quad(lambda x: integrando(x, 1), malla)
        if abs(I0) < ctx.mpf('0.1'):
            raise ArithmeticError('Cuadratura no resuelta: I0 demasiado lejos de 1. Aumentar precisión/paneles.')
        raiz = I1/I0
        candidato = {
            'a': ctx.nstr(a,dps), 'b':ctx.nstr(b,dps),
            'I0':ctx.nstr(I0,dps), 'I1':ctx.nstr(I1,dps),
            'error_conteo_abs':ctx.nstr(abs(I0-1),dps),
            'r_cociente':ctx.nstr(raiz,dps), 'p':ctx.nstr(raiz/(raiz+mu),dps),
            'residuo_score':ctx.nstr(S(raiz),dps),
            'log_verosimilitud':ctx.nstr(perfil(raiz),dps),
            'control_conteo': 'revisar' if abs(I0-1) > ctx.mpf(10)**(-min(dps//2,12)) else 'coincidente'
        }
        if verificar:
            lo, hi = a, b
            flo = S(lo)
            for _ in range(4*(dps+8)):
                mid = (lo+hi)/2
                fm = S(mid)
                if fm == 0:
                    lo = hi = mid
                    break
                if flo*fm > 0:
                    lo, flo = mid, fm
                else:
                    hi = mid
            referencia = (lo+hi)/2
            candidato['r_biseccion_verificacion'] = ctx.nstr(referencia,dps)
            candidato['discrepancia_relativa'] = ctx.nstr(abs(raiz/referencia-1),dps)
        salida['candidatos'].append(candidato)
    valores = [frontera] + [ctx.mpf(c['log_verosimilitud']) for c in salida['candidatos']]
    mejor = max(range(len(valores)), key=lambda k: valores[k])
    if mejor == 0:
        salida['estado_numerico'] = 'frontera de Poisson preferida; sin máximo finito identificado'
    else:
        salida['estado_numerico'] = 'candidato interior preferido'
        salida['r_seleccionado'] = salida['candidatos'][mejor-1]['r_cociente']
        salida['p_seleccionado'] = salida['candidatos'][mejor-1]['p']
    return salida


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('datos', nargs='*', type=int)
    ap.add_argument('--dps', type=int, default=25)
    ap.add_argument('--paneles', type=int, default=24)
    ap.add_argument('--verificar', action='store_true')
    ap.add_argument('--pruebas', action='store_true')
    args = ap.parse_args()
    if args.pruebas:
        casos = [[0,0,0], [0,1], [0,0,2], [0,0,0,0,2,2,2],
                 [0,0,0,1,1,1,3], [0,1,7], [2,2,10]]
        resultados = [estimar(x, dps=20, paneles=16, verificar=True) for x in casos]
        print(json.dumps(resultados, ensure_ascii=False, indent=2))
    else:
        try:
            print(json.dumps(estimar(args.datos,args.dps,args.paneles,args.verificar),ensure_ascii=False,indent=2))
        except (ValueError,ArithmeticError) as exc:
            ap.error(str(exc))

if __name__ == '__main__':
    main()
