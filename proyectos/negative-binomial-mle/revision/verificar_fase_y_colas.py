"""Contrasta la integral real y los tres regímenes de cola con raíces del score."""
from fractions import Fraction
from itertools import product
from mpmath import mp


def bisect(function, low, high, steps=220):
    assert function(low) > 0 > function(high)
    for _ in range(steps):
        mid = (low + high) / 2
        if function(mid) > 0:
            low = mid
        else:
            high = mid
    return (low + high) / 2


def check_phase(counts):
    total = sum(counts)
    a = [mp.mpf(sum(counts[j + 1:])) / total for j in range(len(counts) - 1)]
    mu = sum(a)
    delta = sum(j * aj for j, aj in enumerate(a)) - mu ** 2 / 2
    assert 0 < mu <= 1 and delta > 0
    atoms = [j for j in range(2, len(a)) if a[j]]
    mass = mu ** 2 / 2 - mu ** 3 / 3 + sum(a[j] * j * (j - 1) for j in atoms)
    knots = [mp.mpf(0), mu, *map(mp.mpf, atoms)]
    end = knots[-1]
    def score(r):
        return sum(aj / (r + j) for j, aj in enumerate(a)) - mp.log1p(mu / r)
    root = bisect(score, a[0] ** 2 / (4 * mu), 2 * sum(j*j*aj for j, aj in enumerate(a)) / delta)
    def phase(t):
        if t < mu:
            q = mp.log((mu - t) / t) - sum(aj / (j - t) for j, aj in enumerate(a))
            return mp.mpf('0.5') - mp.atan(q / mp.pi) / mp.pi
        if t == 1:
            return 1  # F(-1)=-a_1<0 when mu<1.
        f = -t * (1 - t) * (sum(aj / (j - t) for j, aj in enumerate(a)) - mp.log1p(-mu / t))
        return int(f < 0)
    for n in (13, 32, 127):
        integral = mp.mpf(0)
        for left, right in zip(knots, knots[1:]):
            width = (right - left) / n
            integral += width * sum(phase(left + width * (i + mp.mpf('0.5'))) for i in range(n))
        assert abs(root - (mass / delta - end + integral)) <= end / (2 * n)


def check_tails():
    base = mp.mpf(1) / 6
    critical = bisect(lambda c: base - c*c*(1-c*mp.log1p(1/c)), mp.mpf('0.01'), mp.mpf(2))
    assert critical / 2 > base
    for power in (Fraction(4), Fraction(3), Fraction(5, 2)):
        errors = []
        for k in (10**4, 10**8, 10**16):
            p = mp.mpf(k) ** (-mp.mpf(power.numerator) / power.denominator)
            mu = 1 + k * p
            delta = (k*k*p - 3*k*p - (k*p)**2) / 2
            def score(r):
                return (1/r + 1/(r+1))/2 + p*(mp.digamma(r+k)-mp.digamma(r)) - mp.log1p(mu/r)
            if power > 3:
                scale = 1 / delta
                target = base
            elif power == 3:
                scale = mp.mpf(k)
                target = critical
            else:
                scale = 1 / mp.sqrt(k*p)
                target = mp.sqrt(base)
            root = bisect(score, scale*target/4, scale*target*4)
            errors.append(abs(root/(scale*target)-1))
        assert errors[-1] < errors[1] < errors[0]
        assert errors[-1] < mp.mpf('0.002')


def check_fixed_moments():
    examples = 0
    for counts in product(range(3), repeat=5):
        total = sum(counts)
        if not total:
            continue
        law = {x: Fraction(a, total) for x, a in enumerate(counts) if a}
        mean = sum(x * w for x, w in law.items())
        second = sum(x*x*w for x, w in law.items())
        if second - mean**2 <= mean:
            continue
        m = second / mean
        d = int(m)
        xi = m - d
        minimum = {d: mean*(1-xi)/d, d+1: mean*xi/(d+1)}
        minimum[0] = 1 - sum(minimum.values())
        assert min(minimum.values()) >= 0
        assert sum(x*w for x, w in minimum.items()) == mean
        assert sum(x*x*w for x, w in minimum.items()) == second
        same = all(law.get(x, 0) == minimum.get(x, 0) for x in set(law) | set(minimum))
        for r in (Fraction(1, 5), Fraction(2), Fraction(9, 2)):
            def expectation(p):
                return sum(w*sum(1/(r+j) for j in range(x)) for x, w in p.items())
            gap = expectation(law) - expectation(minimum)
            assert gap == 0 if same else gap > 0
        examples += 1

    for mean, var in ((Fraction(6, 7), Fraction(48, 49)),
                      (Fraction(2), Fraction(4)), (Fraction(12, 5), Fraction(5))):
        b = -(-mean.numerator // mean.denominator) - 1
        eta = mean - b
        v0 = eta*(1-eta)
        def dec(x):
            return mp.mpf(x.numerator)/x.denominator
        def limit(c):
            return dec(mean-v0)/2 - dec(var-v0)*(c-c*c*mp.log1p(1/c))
        right = mp.mpf(1)
        while limit(right) >= 0:
            right *= 2
        c = bisect(limit, mp.mpf('1e-5'), right)
        for k in (100, 10000, 1000000):
            p = (var-v0)/((k-b)*(k-b-1))
            law = {b: 1-eta+(k-b-1)*p, b+1: eta-(k-b)*p, k: p}
            assert min(law.values()) >= 0 and sum(law.values()) == 1
            assert sum(x*w for x,w in law.items()) == mean
            assert sum(x*x*w for x,w in law.items()) == var+mean**2
            def score(r):
                return sum(dec(w)*(mp.digamma(r+x)-mp.digamma(r)) for x,w in law.items()) - mp.log1p(dec(mean)/r)
            root = bisect(score, c*k/3, 3*c*k)
            if k == 1000000:
                assert abs(root/(k*c)-1) < mp.mpf('0.0001')
    return examples


if __name__ == "__main__":
    mp.dps = 140
    for histogram in ((2, 0, 1), (5, 0, 0, 1), (7, 0, 1, 1, 0, 1),
                      (16, 1, 0, 0, 0, 0, 0, 1), (12, 2, 1, 0, 1)):
        check_phase(histogram)
    check_tails()
    examples = check_fixed_moments()
    print(f"Extremo inferior comprobado en {examples} histogramas y nueve raíces a momentos fijos.")
    print("Comprobados 15 encierros de fase y nueve raíces con soporte creciente.")
