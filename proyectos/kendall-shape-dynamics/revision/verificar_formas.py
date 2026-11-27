"""Deriva las cifras decimales con redondeo dirigido y reproduce las órbitas."""
import argparse
import cmath
import csv
import hashlib
import math
import random
from pathlib import Path


HERE = Path(__file__).resolve().parent
AXES = ((math.sqrt(3)/2, 0.5), (math.sqrt(3)/2,-0.5), (0,1))


def matrices():
    table = []
    for q in range(90):
        u,v = AXES[q%3]
        theta = math.tau*(q//3+0.5)/30
        delta = (2/3)*(cmath.exp(1j*theta)-1)
        table.append((1+delta*u*u,delta*u*v,1+delta*v*v))
    return table


def orbit(blocks):
    table = matrices()
    x,y = 1/math.sqrt(2), -1j/math.sqrt(2)
    accepted = saved = 0
    sums = [0.0]*4
    for q in blocks:
        if q>=90:
            continue
        a,b,c = table[q]
        x,y = a*x+b*y,b*x+c*y
        norm = math.hypot(abs(x),abs(y))
        x,y = x/norm,y/norm
        accepted += 1
        if accepted%10:
            continue
        prod = 2*x*y.conjugate()
        coords = (prod.real,prod.imag,abs(x)**2-abs(y)**2,abs(prod.imag))
        for i,value in enumerate(coords):
            sums[i] += value
        saved += 1
    return accepted,saved,math.hypot(*sums[:3])/saved,sums[3]/saved


def digits(name, n):
    import gmpy2 as g
    scale = g.mpz(10)**n
    bounds = []
    for direction in (g.RoundDown,g.RoundUp):
        with g.context(g.get_context(),precision=scale.bit_length()+80,round=direction):
            value = {"pi":g.const_pi,"e":lambda:g.exp(1),"raiz2":lambda:g.sqrt(2)}[name]()
            bounds.append(g.mpz(g.floor(value*scale)))
    assert bounds[0]==bounds[1]
    return (bounds[0]%scale).digits(10).zfill(n)


def experiment():
    for name in ("pi","e","raiz2","iid"):
        if name=="iid":
            rng = random.Random(20261127)
            d = "".join(str(rng.randrange(10)) for _ in range(1000000))
        else:
            d = digits(name,1000000)
        stats = orbit(int(d[j:j+2]) for j in range(0,len(d),2))
        yield [name,hashlib.sha256(d.encode("ascii")).hexdigest(),str(stats[0]),str(stats[1]),
               f"{stats[2]:.8f}",f"{stats[3]:.8f}"]


def check_geometry():
    from math import isclose
    root = math.sqrt(3)
    for k in range(3):
        for q in range(k,90,3):
            theta = math.tau*(q//3+0.5)/30
            r = cmath.exp(1j*theta)
            a,b,c = matrices()[q]
            assert abs(a*c-b*b-(1+2*r)/3)<2e-15
            for x,y in ((1,0),(1,1j),(1,-1j),(1+2j,-3+4j)):
                z = [-x/math.sqrt(2)-y/math.sqrt(6),x/math.sqrt(2)-y/math.sqrt(6),2*y/math.sqrt(6)]
                area = ((z[1]-z[0]).conjugate()*(z[2]-z[0])).imag/2
                assert isclose(area,-root*(x*y.conjugate()).imag/2,abs_tol=1e-13)
                z[k] *= r
                assert abs((z[1]-z[0])/math.sqrt(2) - (a*x+b*y)) < 4e-15
                assert abs((2*z[2]-z[0]-z[1])/math.sqrt(6) - (b*x+c*y)) < 5e-15
    print("90 matrices y 360 rotaciones directas comprobadas.")


if __name__=="__main__":
    parser=argparse.ArgumentParser()
    parser.add_argument("--millon",action="store_true",help="requiere gmpy2")
    args=parser.parse_args()
    check_geometry()
    if args.millon:
        with (HERE/"orbitas.csv").open(encoding="utf-8",newline="") as handle:
            assert list(experiment()) == list(csv.reader(handle))[1:]
        print("Cuatro secuencias de un millón de cifras verificadas.")
