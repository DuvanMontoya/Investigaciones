"""Pruebas mínimas de definición, historia, exactitud y sensibilidad."""
from fractions import Fraction
import numpy as np
from histonumeros import H, distance, U64

def test_equal_value_not_equal_structure():
    a=H.const(2)+H.const(3)
    b=H.const(20)/H.const(4)
    assert a.exact(Fraction(0)) == b.exact(Fraction(0)) == 5
    assert a != b

def test_non_associative_structure():
    a=(H.const(2)+3)+4
    b=H.const(2)+(H.const(3)+4)
    assert a.exact(Fraction(0)) == b.exact(Fraction(0))
    assert a != b

def test_example_rounding():
    a=(H.const(10**16)+1)-10**16
    b=(H.const(10**16)-10**16)+1
    assert a.exact(Fraction(0)) == b.exact(Fraction(0)) == 1
    assert a.size() == b.size() == 5
    assert a.eval64(np.array([0.0]))[0] == 0
    assert b.eval64(np.array([0.0]))[0] == 1
    # Para un error absoluto en la primera suma de A, el adjunto es 1,
    # mientras que su factor de sensibilidad relativa es del orden de 10**16.
    assert float(a.fragility(np.array([0.0]))[0]) > 0.5
    assert float(b.fragility(np.array([0.0]))[0]) < 1e-14

def test_well_behaved_factorization():
    x=H.var()
    a=x*x-1
    b=(x-1)*(x+1)
    for z in [Fraction(11,10),Fraction(-3,7),Fraction(13,3)]:
        assert a.exact(z)==b.exact(z)==z*z-1
    xx=np.array([1+2**-52])
    assert b.eval64(xx)[0] > 0
    assert a.eval64(xx)[0] > 0

def test_distance_pseudometric():
    x=H.var()
    p=np.array([0.0,1.1,1+2**-52,2.,-1.3])
    a=x*x-1
    b=(x-1)*(x+1)
    c=((x*x)+(2**50))-((2**50)+1)
    f=[z.eval64(p) for z in (a,b,c)]
    assert distance(f[0],f[1])<=distance(f[0],f[2])+distance(f[2],f[1])+1e-12
    assert distance(f[0],f[0])==0
    assert distance(f[0],f[1])==distance(f[1],f[0])
