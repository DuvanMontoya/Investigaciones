from fractions import Fraction as F
from mpmath import mp

mp.dps = 75


def decimal(q):
    return mp.mpf(q.numerator)/q.denominator



def check_bounded_support():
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


def histogram(n, escape, fixed_ones=F(0)):
    """Histograma de media uno y semiexceso 1/n, sin expandir la muestra."""
    k, large = n, n*n
    small_excess = max(F(0), 1-escape)*F(2, n)
    large_excess = escape*F(2, n)+fixed_ones
    mass_k = small_excess/(k*(k-2))
    mass_large = large_excess/(large*(large-2))
    excess_escape = max(F(0), escape-1)*F(2, n)
    mass_one = fixed_ones+excess_escape
    mass_two = (1-mass_one-k*mass_k-large*mass_large)/2
    positive = {1: mass_one, 2: mass_two, k: mass_k, large: mass_large}
    assert all(p >= 0 for p in positive.values())
    assert sum(positive.values()) <= 1
    assert sum(x*p for x, p in positive.items()) == 1
    assert sum(x*x*p for x, p in positive.items()) == 2+F(2, n)
    return positive


def scaled_score(z, n, positive):
    r = mp.mpf(n)*z
    raw = mp.fsum(decimal(p)*(mp.digamma(r+x)-mp.digamma(r))
                  for x, p in positive.items() if p)
    return n*r*r*(raw-mp.log1p(1/r))


def bisect_decreasing_sign(function, lower, upper):
    assert function(lower) > 0 > function(upper)
    for _ in range(90):
        middle = (lower+upper)/2
        if function(middle) > 0:
            lower = middle
        else:
            upper = middle
    return (lower+upper)/2


def check_tail_limits():
    test_z = list(map(mp.mpf, ("0.2", "0.5", "1.5", "3")))
    sizes = (120, 1200, 12000, 120000)
    for escape in (F(0), F(1, 3), F(2, 3)):
        c = decimal(escape)

        def limit(z):
            integral = mp.mpf("0.5")-z+z*z*mp.log1p(1/z)
            return -1+c+1/(6*z)+2*(1-c)*integral

        root = bisect_decreasing_sign(limit, mp.mpf("0.1"), mp.mpf(5))
        previous_error = mp.inf
        for n in sizes:
            law = histogram(n, escape)
            recovered = bisect_decreasing_sign(
                lambda z: scaled_score(z, n, law), mp.mpf("0.1"), mp.mpf(5))
            error = abs(recovered-root)
            assert error < previous_error/5
            previous_error = error
        assert previous_error < mp.mpf("0.00004")
        for z in test_z:
            assert abs(scaled_score(z, sizes[-1], law)-limit(z)) < mp.mpf("0.00006")
            integral = mp.mpf("0.5")-z+z*z*mp.log1p(1/z)
            assert abs(integral-mp.quad(lambda x: x*x/(z+x), [0, 1])) < mp.mpf("1e-65")
        print("Masa en infinito:", str(escape), "límite del estimador reescalado:", mp.nstr(root, 10))

    for escape in (F(1), F(3, 2)):
        n = 100_000
        law = histogram(n, escape)
        for z in (mp.mpf("0.5"), mp.mpf(3), mp.mpf(30)):
            assert scaled_score(z, n, law) > 0
            limit = -1+decimal(escape)+1/(6*z)
            assert abs(scaled_score(z, n, law)-limit) < mp.mpf("0.003")

    n = 12_000
    underdispersed_limit = histogram(n, escape=F(1), fixed_ones=F(1, 4))
    assert scaled_score(mp.mpf(100), n, underdispersed_limit) > 100
    print("Se comprobaron la transición en masa uno y el límite subdisperso.")


if __name__ == "__main__":
    check_bounded_support()
    check_tail_limits()
