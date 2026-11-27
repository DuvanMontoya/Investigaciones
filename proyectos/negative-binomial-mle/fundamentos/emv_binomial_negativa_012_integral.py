#!/usr/bin/env python3
"""EMV de la binomial negativa para muestras cuyos valores son 0, 1 y 2.

Calcula una representación integral exacta mediante cuadratura numérica.
No es una forma cerrada finita en funciones especiales, y la cuadratura
no devuelve por sí sola un intervalo de error certificado.

Modelo (no truncado):
    P(X=x) = Gamma(r+x)/(Gamma(r) x!) * p**r * (1-p)**x.
Ambos parámetros son desconocidos. Solo los valores OBSERVADOS son 0,1,2.

Dependencia: python -m pip install mpmath
Ejemplos:
    python emv_binomial_negativa_012_integral.py 2 0 1
    python emv_binomial_negativa_012_integral.py 49 0 1 --dps 80
    python emv_binomial_negativa_012_integral.py --self-test

Fórmula: con mu=(n1+2*n2)/n, c=n2/n, Delta=c-mu**2/2>0,
    M = mu**2/2 - mu**3/3,
    Q(t) = (mu-c)/t - c/(1-t) + log((mu-t)/t),
    theta(t) = pi/2 - atan(Q(t)/pi),
    r_hat = M/Delta - mu + integral_0^mu theta(t) dt/pi.
Se toman theta(0)=0 y theta(mu)=pi por continuidad.

--self-test compara con bisección de la ecuación original. Esa búsqueda
se usa SOLO en la verificación; no interviene en el evaluador integral.
"""
from __future__ import annotations

import argparse
import json
from typing import Any

try:
    import mpmath
except ImportError as exc:
    raise SystemExit("Instale la dependencia: python -m pip install mpmath") from exc


def estimar(n0: int, n1: int, n2: int, dps: int = 60) -> dict[str, Any]:
    """Evalúa el EMV por cuadratura; decide la sobredispersión con enteros."""
    counts = (n0, n1, n2)
    if any(isinstance(x, bool) or not isinstance(x, int) or x < 0 for x in counts):
        raise ValueError("Las tres frecuencias deben ser enteros no negativos.")
    if isinstance(dps, bool) or not isinstance(dps, int) or dps < 20:
        raise ValueError("dps debe ser un entero de al menos 20.")
    n = sum(counts)
    if n == 0:
        raise ValueError("La muestra no puede estar vacía.")
    total = n1 + 2*n2
    if total == 0:
        raise ValueError("Muestra completamente nula: r no se identifica en la frontera p=1.")
    ctx = mpmath.mp.clone()
    ctx.dps = dps + 15  # Dígitos de guarda, no una garantía formal de error.
    mu = ctx.mpf(total)/n
    c = ctx.mpf(n2)/n
    delta_numerator = 2*n*n2 - total*total
    delta = ctx.mpf(delta_numerator)/(2*n*n)
    fmt = lambda value: ctx.nstr(value, dps)
    common: dict[str, Any] = {
        "n0": n0, "n1": n1, "n2": n2, "n": n,
        "mu": fmt(mu), "c": fmt(c), "Delta": fmt(delta),
    }
    if delta_numerator <= 0:
        return {**common, "estado": "No hay EMV positivo finito; supremo en el límite Poisson.",
                "r": "inf", "limite_p": "1"}

    def phase(t: Any) -> Any:
        if t == 0:
            return ctx.mpf(0)
        if t == mu:
            return ctx.pi
        a = mu*(1-t) - c + t*(1-t)*ctx.log((mu-t)/t)
        b = ctx.pi*t*(1-t)
        return ctx.atan2(b, a)

    parts = [ctx.mpf(0), mu/4, mu/2, 3*mu/4, mu]
    integral = ctx.quad(phase, parts)/ctx.pi
    moment = mu**2/2 - mu**3/3
    r = moment/delta - mu + integral
    p = r/(r+mu)
    residual = (mu-c)/r + c/(r+1) - ctx.log1p(mu/r)
    if not (r > 0 and 0 < p < 1):
        raise ArithmeticError("Resultado no admisible: aumente la precisión y revise los datos.")
    return {
        **common,
        "estado": "EMV finito, evaluado por cuadratura de una representación integral exacta.",
        "r": fmt(r), "p": fmt(p),
        "integral_theta_sobre_pi": fmt(integral),
        "residuo_ecuacion_original": fmt(residual),
        "advertencia": "Los decimales y el residuo son numéricos; no constituyen una cota certificada.",
    }


def self_test() -> None:
    """Compara dos cálculos diferentes, sin usar la comparación para estimar."""
    ctx = mpmath.mp.clone()
    ctx.dps = 85
    for counts in [(2, 0, 1), (4, 1, 1), (49, 0, 1), (59, 22, 19), (5801, 2398, 1801)]:
        result = estimar(*counts, dps=65)
        n = sum(counts)
        mu = ctx.mpf(counts[1]+2*counts[2])/n
        c = ctx.mpf(counts[2])/n
        delta = c-mu**2/2
        moment = mu**2/2-mu**3/3
        # De Delta=int t(1-t)/(r+t) dt se deducen estos límites.
        left, right = moment/delta-mu, moment/delta
        def g(r: Any) -> Any:
            return mu*(r+1)-c-r*(r+1)*ctx.log1p(mu/r)
        assert left > 0 and g(left) > 0 and g(right) < 0
        for _ in range(260):
            mid = (left+right)/2
            if g(mid) > 0:
                left = mid
            else:
                right = mid
        reference = (left+right)/2
        relative_error = abs(ctx.mpf(result["r"])-reference)/reference
        assert relative_error < ctx.mpf("1e-60"), (counts, relative_error)
        print(counts, "r =", ctx.nstr(reference, 34),
              "diferencia relativa =", ctx.nstr(relative_error, 5))
    assert estimar(1, 0, 1)["r"] == "inf"
    assert estimar(0, 5, 0)["r"] == "inf"
    print("Verificaciones completadas. No equivalen a una prueba de originalidad.")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("frecuencias", nargs="*", type=int, help="n0 n1 n2, en ese orden")
    parser.add_argument("--dps", type=int, default=60)
    parser.add_argument("--self-test", action="store_true")
    args = parser.parse_args()
    if args.self_test:
        self_test()
        return
    if len(args.frecuencias) != 3:
        parser.error("Indique exactamente n0 n1 n2, o use --self-test.")
    try:
        result = estimar(*args.frecuencias, dps=args.dps)
    except (ValueError, ArithmeticError) as exc:
        parser.error(str(exc))
    print(json.dumps(result, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
