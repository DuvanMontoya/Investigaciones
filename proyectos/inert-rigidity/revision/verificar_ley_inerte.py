"""Conteo exacto de factores de (n²+1)/2 sobre las entradas inertes."""
from array import array
import csv
from fractions import Fraction
from itertools import product
from math import gcd, isqrt, prod
from pathlib import Path

CUTS = (1000, 10_000, 100_000, 1_000_000)
FIELDS = ('X','entradas','suma_omega','suma_Omega','suma_omega_cuadrado','salidas_primas','sin_factor_pequeno')


def primes_to(limit):
    sieve = bytearray([1])*(limit+1)
    sieve[:2] = bytes(2)
    for p in range(2,isqrt(limit)+1):
        if sieve[p]:
            start=p*p
            sieve[start::p] = bytes((limit-start)//p+1)
    return [p for p in range(2,limit+1) if sieve[p]]


def root_minus_one(p):
    nonresidue=2
    while pow(nonresidue,(p-1)//2,p)==1:
        nonresidue+=1
    root=pow(nonresidue,(p-1)//4,p)
    assert (root*root+1)%p==0
    return root


def exact_counts(limit):
    # Índice i para la entrada impar n = 2i+1.
    size=(limit+1)//2
    residual=array('Q',(((2*i+1)**2+1)//2 for i in range(size)))
    inert=bytearray([1])*size
    distinct=bytearray(size)
    multiple=bytearray(size)
    smallest=array('Q',[0])*size
    threshold=isqrt((limit**2+1)//2)
    for p in primes_to(limit):
        if p%4!=1:
            continue
        start=(p-1)//2
        inert[start::p]=bytes((size-1-start)//p+1)
        if p>threshold:
            continue
        root=root_minus_one(p)
        for residue in (root,p-root):
            odd=residue if residue%2 else residue+p
            for i in range((odd-1)//2,size,p):
                if not inert[i]:
                    continue
                value=residual[i]
                assert value%p==0
                if not smallest[i]:
                    smallest[i]=p
                distinct[i]+=1
                while value%p==0:
                    value//=p
                    multiple[i]+=1
                residual[i]=value
    for i in range(size):
        if inert[i] and residual[i]>1:
            distinct[i]+=1
            multiple[i]+=1
            if not smallest[i]:
                smallest[i]=residual[i]
    return inert,distinct,multiple,smallest


def threshold_integer(X):
    # Menor entero t con t >= X^(23/100), sin aritmética flotante.
    lo,hi=1,X
    target=X**23
    while lo<hi:
        mid=(lo+hi)//2
        if mid**100<target:
            lo=mid+1
        else:
            hi=mid
    assert (lo-1)**100 < target <= lo**100
    return lo


def tables():
    mask,omega,big,least=exact_counts(max(CUTS))
    rows=[]
    for x in CUTS:
        cutoff=threshold_integer(x)
        count=s1=s2=sq=prime=rough=0
        for i in range((x+1)//2):
            if not mask[i]:
                continue
            count+=1
            s1+=omega[i]
            s2+=big[i]
            sq+=omega[i]**2
            prime+=int(big[i]==1)
            if not least[i] or least[i]>=cutoff:
                rough+=1
                assert big[i]<=8
        rows.append(dict(zip(FIELDS,(x,count,s1,s2,sq,prime,rough))))
    return rows


def check_direct():
    from sympy import factorint
    mask,omega,big,least=exact_counts(12_000)
    for i,flag in enumerate(mask):
        n=2*i+1
        assert bool(flag)==all(p%4==3 for p in factorint(n))
        if flag:
            factors=factorint((n*n+1)//2)
            assert all(p%4==1 for p in factors)
            assert (omega[i],big[i],least[i])==(len(factors),sum(factors.values()),min(factors,default=0))


def check_residues():
    for d in (5,13,17,25,125,169,5*13,25*13,5*13*17):
        units=[a for a in range(d) if gcd(a,d)==1]
        solutions=sum((a*a+1)%d==0 for a in units)
        assert solutions==2**sum(d%p==0 for p in (5,13,17))
    primes=(5,13,17)
    d=prod(primes)
    units=[a for a in range(d) if gcd(a,d)==1]
    for j in range(1,7):
        observed=Fraction(sum(sum((a*a+1)%p==0 for p in primes)**j for a in units),len(units))
        model=0
        for bits in product((0,1),repeat=len(primes)):
            weight=prod(Fraction(2 if bit else p-3,p-1) for p,bit in zip(primes,bits))
            model+=weight*sum(bits)**j
        assert observed==model


if __name__=='__main__':
    check_residues()
    check_direct()
    with Path(__file__).with_name('factores_inertes.csv').open(encoding='utf8',newline='') as stream:
        archive=[{k:int(v) for k,v in row.items()} for row in csv.DictReader(stream)]
    assert tables()==archive
    print('Seis momentos de residuos, 6000 entradas impares y cuatro cortes hasta un millón comprobados.')
