from fractions import Fraction
from pathlib import Path
import csv

def alternating_digits(n,p):
    total, sign = 0,1
    while n:
        n,digit = divmod(n,p)
        total += sign*digit
        sign = -sign
    return total

def valuation(n,p):
    k = 0
    while n%p == 0:
        n//=p
        k+=1
    return k

def digital(r,p):
    scale = p**valuation(r,p)
    n = 2*(r//scale)-1
    return (n-alternating_digits(n,p))//(p+1)

for p in (3,5,7,11,13):
    for r in range(2,501):
        observed = sum(valuation(r*r-c*c,p)%2 for c in range(1,r))
        assert digital(r,p)==observed

project = Path(__file__).resolve().parents[1]
with (project/"auditoria_agosto/auditoria_resultados/contraejemplo_discreto_haar.csv").open(encoding="utf-8-sig") as f:
    archived = list(csv.DictReader(f))
assert len(archived)==10
for row in archived:
    n,r = int(row["n"]),int(row["R_n"])
    failures = digital(r,3)
    assert failures==int(row["fallos_discretos"])
    assert failures-Fraction(r-1,2)==-Fraction(n,2)
for p in (3,5,7,11,13):
    for m in (0,1,3):
        for n in range(1,21):
            u=1+sum(p**(2*j) for j in range(1,n+1))
            r=p**m*u
            delta=digital(r,p)-Fraction(2*(r-1),p**m*(p+1))
            assert delta==(Fraction(2,p**m)-2-2*n)/(p+1)
print("2495 intervalos enumerados, diez filas históricas y 300 discrepancias exactas.")
