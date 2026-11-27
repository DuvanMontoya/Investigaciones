#!/usr/bin/env python3
"""Verificaciones reproducibles de las identidades del EMV binomial negativo.

Instalacion: python -m pip install sympy mpmath
Ejecucion: python verificacion_emv.py --dps 80 --salida resultados.json

Las comprobaciones simbolicas verifican identidades algebraicas.
Las comprobaciones numericas NO prueban no-elementariedad ni certifican decimales.
El argumento de no-Liouvillianidad utiliza un teorema de Rosenlicht, no este script.
"""
from __future__ import annotations
import argparse
import json
from fractions import Fraction
from pathlib import Path
from typing import Any

try:
    import sympy as sp
    import mpmath as mp
except ImportError as exc:
    raise SystemExit("Instale dependencias: python -m pip install sympy mpmath") from exc


def mp_fraction(value: Fraction) -> mp.mpf:
    return mp.mpf(value.numerator) / value.denominator


def symbolic_checks() -> dict[str, Any]:
    r, mu, c, w, u = sp.symbols("r mu c w u")
    E = mu/r - c/(r*(r + 1))
    score = E - sp.log(1 + mu/r)
    quadratic = sp.factor(E*r**2 + (E - mu)*r + c - mu)
    expected = ((c-mu)*u**2 + (mu*w-mu**2+2*mu-2*c)*u
                + mu*(mu-1)*w + mu**2-mu+c)
    transformed = sp.factor(expected - mu*(u+mu-1)*(w-E.subs(r, mu/(u-1))))
    inverse_derivative = 1/(r*(r+1)*sp.diff(score, r))
    derivative_formula = r*(r+1)*(r+mu)/(c*(2*r+1)*(r+mu)-mu**2*(r+1)**2)
    derivative_check = sp.factor(inverse_derivative-derivative_formula)
    discriminant = sp.factor(sp.discriminant(expected, u))
    target_discriminant = mu**2*((w+mu)**2-4*c*w)
    discriminant_check = sp.factor(discriminant-target_discriminant)
    assert quadratic == transformed == derivative_check == discriminant_check == 0

    # Verificacion simbolica de la transformacion general a u = 1/p.
    a = sp.symbols("a0:5")
    E_general = sum(a[j]/(r+j) for j in range(5))
    phi = a[0]*(u-1)/mu + sum(a[j]*(u-1)/(mu+j*(u-1)) for j in range(1,5))
    assert sp.factor(E_general.subs(r,mu/(u-1))-phi) == 0
    residues = []
    for j in range(1,5):
        pole = 1-mu/sp.Integer(j)
        term = a[j]*(u-1)/(mu+j*(u-1))
        residue = sp.simplify(sp.limit((u-pole)*term,u,pole))
        assert sp.simplify(residue+a[j]*mu/sp.Integer(j)**2) == 0
        residues.append(str(residue))
    return {
        "identidad_cuadratica": str(quadratic),
        "transformacion_exponencial": str(transformed),
        "identidad_derivada_inversa": str(derivative_check),
        "discriminante": str(discriminant),
        "residuos_generales_K5": residues,
        "estado": "Identidades verificadas simbolicamente; no es verificacion formal del teorema."
    }


def score_012(r: mp.mpf, mu: mp.mpf, c: mp.mpf) -> mp.mpf:
    return (mu-c)/r + c/(r+1) - mp.log1p(mu/r)


def root_012(mu_q: Fraction, c_q: Fraction, dps: int) -> mp.mpf:
    if not (0 < mu_q < 1 and mu_q**2/2 < c_q <= mu_q/2):
        raise ValueError("Se requiere 0 < mu < 1 y mu^2/2 < c <= mu/2.")
    mu, c = mp_fraction(mu_q), mp_fraction(c_q)
    delta = c-mu**2/2
    lo = (mu-c)**2/(4*mu)
    hi = 2*c/delta
    if not (score_012(lo,mu,c)>0 and score_012(hi,mu,c)<0):
        raise ArithmeticError("No se verifico el cambio de signo de las cotas.")
    for _ in range(4*dps+80):
        mid = (lo+hi)/2
        if mid == lo or mid == hi:
            return mid
        if score_012(mid,mu,c) > 0:
            lo = mid
        else:
            hi = mid
    return (lo+hi)/2


def phase_root(mu: mp.mpf, c: mp.mpf) -> mp.mpf:
    delta = c-mu**2/2
    M = mu**2/2-mu**3/3
    def theta(t: mp.mpf) -> mp.mpf:
        if t <= 0:
            return mp.mpf(0)
        if t >= mu:
            return mp.pi
        q = (mu-c)/t-c/(1-t)+mp.log((mu-t)/t)
        return mp.atan2(mp.pi,q)
    nodes = [mu*mp.mpf(k)/8 for k in range(9)]
    return M/delta-mu+mp.quad(theta,nodes)/mp.pi


def numerical_checks(dps: int) -> list[dict[str, str]]:
    pairs = [(Fraction(1,2),Fraction(13,100)),
             (Fraction(1,2),Fraction(1,6)),
             (Fraction(1,2),Fraction(1,5)),
             (Fraction(1,2),Fraction(6,25)),
             (Fraction(2,3),Fraction(1,3))]
    result = []
    with mp.workdps(dps+20):
        for mu_q,c_q in pairs:
            mu,c = mp_fraction(mu_q),mp_fraction(c_q)
            r = root_012(mu_q,c_q,dps+20)
            integral_r = phase_root(mu,c)
            E = (mu-c)/r+c/(r+1)
            u = 1+mu/r
            w = mp.log(u)
            polynomial = ((c-mu)*mp.exp(2*w)
                          +(mu*w-mu**2+2*mu-2*c)*mp.exp(w)
                          +mu*(mu-1)*w+mu**2-mu+c)
            derivative = r*(r+1)*(r+mu)/(c*(2*r+1)*(r+mu)-mu**2*(r+1)**2)
            # Comparacion independiente de la derivada con la integral positiva.
            derivative_integral = -1/mp.quad(lambda t: t*(1-t)/(r+t)**2,[0,mu])
            relative_phase = abs(integral_r-r)/max(abs(r),mp.mpf(1))
            tol = mp.power(10,-dps+10)
            if not (relative_phase < tol and abs(score_012(r,mu,c)) < tol
                    and abs(polynomial) < tol and abs(derivative/derivative_integral-1)<tol):
                raise ArithmeticError("Fallo una comprobacion numerica a la tolerancia solicitada.")
            fmt = lambda x: mp.nstr(x, min(dps,55))
            result.append({
                "mu": str(mu_q), "c": str(c_q),
                "r_biseccion": fmt(r), "p": fmt(1/u),
                "r_integral": fmt(integral_r), "dr_dc": fmt(derivative),
                "residuo_score": fmt(score_012(r,mu,c)),
                "residuo_cuadratica": fmt(E*r*r+(E-mu)*r+c-mu),
                "residuo_ecuacion_exponencial": fmt(polynomial),
                "discrepancia_integral_escalada": fmt(relative_phase),
                "discrepancia_derivada_relativa": fmt(abs(derivative/derivative_integral-1)),
            })
    return result


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--dps",type=int,default=80)
    parser.add_argument("--salida",type=Path,default=Path("resultados.json"))
    args = parser.parse_args()
    if args.dps < 30:
        parser.error("Use al menos 30 digitos de precision.")
    output = {
        "advertencia": "No prueba no-Liouvillianidad, no certifica decimales y no acredita originalidad.",
        "precision_solicitada": args.dps,
        "digitos_internos": args.dps+20,
        "versiones": {"sympy":sp.__version__,"mpmath":mp.__version__},
        "simbolico":symbolic_checks(),
        "numerico":numerical_checks(args.dps),
    }
    args.salida.parent.mkdir(parents=True,exist_ok=True)
    args.salida.write_text(json.dumps(output,ensure_ascii=False,indent=2),encoding="utf-8")
    print(json.dumps(output,ensure_ascii=False,indent=2))

if __name__ == "__main__":
    main()
