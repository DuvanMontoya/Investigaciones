from fractions import Fraction as F
from mpmath import mp

mp.dps = 75
def decimal(q):
    return mp.mpf(q.numerator)/q.denominator

for k in (2,3,5,10):
    base = F(k-1,k)
    limit = F((k-1)**2,6)
    errors = []
    for denom in (100,10000,1000000):
        prob = base-F(1,denom)
        mu = k*prob
        delta = mu*(k-1-mu)/2
        def score(r):
            return decimal(prob)*sum(1/(r+j) for j in range(k))-mp.log1p(decimal(mu)/r)
        left, right = mp.mpf("0.0001"), 2*decimal(limit/delta)+100
        assert score(left)>0>score(right)
        for _ in range(160):
            mid = (left+right)/2
            if score(mid)>0:
                left = mid
            else:
                right = mid
        errors.append(abs(decimal(delta)*(left+right)/2-decimal(limit)))
    assert errors[2] < errors[1]/50 < errors[0]/2500
    assert errors[2] < decimal(limit)/10000
print("Doce raíces a 75 cifras de precisión de trabajo confirman el límite en cuatro familias extremales.")
