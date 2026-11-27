"""Encierro del EMV mediante enteros/racionales exactos y cotas de log.

El decimal de entrada sólo propone un intervalo. Se acepta únicamente si
las dos evaluaciones racionales exactas demuestran los signos requeridos.
No certifica el error interno del algoritmo de cuadratura.
"""
from __future__ import annotations
from fractions import Fraction
from decimal import Decimal, localcontext, ROUND_FLOOR
import json
from pathlib import Path
from emv_global import Data

def log_bounds(z: Fraction, terms: int):
    if z <= 0:
        raise ValueError('Se requiere z>0.')
    t = z/(2+z)
    power = t
    t2 = t*t
    total = Fraction(0)
    for k in range(terms):
        total += power/(2*k+1)
        power *= t2
    lower = 2*total
    remainder_upper = 2*power/((2*terms+1)*(1-t2))
    return lower, lower+remainder_upper

def certified_score_sign(data: Data, r: Fraction, max_terms: int=2048):
    if r <= 0:
        raise ValueError('r debe ser positivo.')
    rational_part = sum((a/(r+j) for j,a in enumerate(data.a)), Fraction(0))
    terms = 8
    while terms <= max_terms:
        lower, upper = log_bounds(data.mu/r, terms)
        if rational_part > upper:
            return 1, terms
        if rational_part < lower:
            return -1, terms
        terms *= 2
    raise ArithmeticError('No se separó el signo: aumentar max_terms.')

def certify_from_decimal(data: Data, estimate: str, places: int=28):
    with localcontext() as ctx:
        ctx.prec=max(len(estimate)+10,places+40)
        scaled=Decimal(estimate)*(Decimal(10)**places)
        floor=int(scaled.to_integral_value(rounding=ROUND_FLOOR))
        scale=10**places
        left,right=Fraction(floor,scale),Fraction(floor+1,scale)
        ls,ln=certified_score_sign(data,left)
        rs,rn=certified_score_sign(data,right)
        if (ls,rs)!=(1,-1):
            raise ArithmeticError('El intervalo propuesto no quedó certificado.')
        return {
            'left':format(Decimal(floor)/(Decimal(10)**places),f'.{places}f'),
            'right':format(Decimal(floor+1)/(Decimal(10)**places),f'.{places}f'),
            'width':f'1e-{places}', 'left_score_sign':ls,'right_score_sign':rs,
            'left_log_terms':ln,'right_log_terms':rn,
            'method':'Fraction: exact rational log series bounds; no floating-point sign decisions',
        }

if __name__=='__main__':
    import argparse
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--input',default='resultados_65.json')
    p.add_argument('--output',default='intervalos_certificados.json')
    p.add_argument('--places',type=int,default=28)
    args=p.parse_args()
    result=[]
    for rec in json.loads(Path(args.input).read_text()):
        counts={int(x):f for x,f in rec['counts'].items()}
        cert=certify_from_decimal(Data.from_counts(counts),rec['r_integral'],args.places)
        cert['case']=rec['case']
        cert['counts']=counts
        result.append(cert)
        print(json.dumps(cert,ensure_ascii=False),flush=True)
    Path(args.output).write_text(json.dumps(result,ensure_ascii=False,indent=2),encoding='utf-8')
