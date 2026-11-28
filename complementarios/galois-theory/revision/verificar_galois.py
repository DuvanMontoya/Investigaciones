from collections import Counter
from itertools import combinations, product
from math import lcm, isqrt

import sympy as s

x,a,y=s.symbols("x a y")
def verify_classical_examples():
    for n in range(2,11):
        expected=(-1)**(n*(n-1)//2)*n**n*(-a)**(n-1)
        assert s.expand(s.discriminant(x**n-a,x)-expected)==0
    for f,disc,pair,order in ((x**4-4*x**2+2,2048,s.sqrt(2),4),(x**4-2,-2048,s.sqrt(-2),8)):
        assert s.discriminant(f,x)==disc
        assert s.polys.numberfields.galois_group(f,x)[0].order()==order
        factors=s.factor_list(f,extension=pair)[1]
        assert sorted(s.degree(v,x) for v,_ in factors)==([2,2] if order==4 else [4])
    f=s.Poly(x**5-x-1,x,modulus=3)
    assert (s.Poly(x**9-x,x,modulus=3)%f).as_expr()==x**4+1
    assert f.is_irreducible and s.discriminant(x**5-x-1,x)==2869
    print("Nueve discriminantes simbólicos, dos resoluciones cuárticas y la quíntica comprobados.")



def is_square_in_q(value):
    value = s.Rational(value)
    return value > 0 and isqrt(int(value.p))**2 == value.p and isqrt(int(value.q))**2 == value.q


def classify_quartic(p, q, r):
    f = x**4+p*x**2+q*x+r
    disc = s.discriminant(f, x)
    resolvent = s.Poly(y**3-p*y*y-4*r*y+4*p*r-q*q, y)
    assert s.discriminant(resolvent, y) == disc
    factors = resolvent.factor_list()[1]
    degrees = sorted(factor.degree() for factor, multiplicity in factors)
    if degrees == [1, 1, 1]:
        return "V4"
    if degrees == [3]:
        return "A4" if is_square_in_q(disc) else "S4"
    assert degrees == [1, 2]
    line = next(factor for factor, multiplicity in factors if factor.degree() == 1)
    y0 = -line.TC()/line.LC()
    d = y0-p if y0 != p else y0**2-4*r
    assert d != 0 and not is_square_in_q(d)
    return "C4" if is_square_in_q(d*disc) else "D4"


def check_quartic(p, q, r):
    predicted = classify_quartic(p, q, r)
    group, even = s.polys.numberfields.galois_group(x**4+p*x**2+q*x+r, x)
    order = group.order()
    if order == 4:
        observed = "C4" if group.is_cyclic else "V4"
    else:
        observed = {8: "D4", 12: "A4", 24: "S4"}[order]
    assert predicted == observed
    assert even == (observed in {"V4", "A4"})
    return predicted


def verify_quartic_decision():
    p, q, r = s.symbols("p q r")
    f = x**4+p*x**2+q*x+r
    resolvent = y**3-p*y**2-4*r*y+4*p*r-q*q
    assert s.expand(s.discriminant(f, x)-s.discriminant(resolvent, y)) == 0
    samples = [
        (-10, 0, 1, "V4", 384**2),
        (-7, 3, 1, "A4", 183**2),
        (0, -1, -1, "S4", -283),
        (0, 5, 5, "C4", 5*55**2),
        (-8, 5, 1, "D4", 101*25**2),
        (-4, 0, 2, "C4", 2048),
        (0, 0, -2, "D4", -2048),
    ]
    for a, b, c, expected, disc in samples:
        poly = s.Poly(x**4+a*x**2+b*x+c, x)
        assert poly.is_irreducible and s.discriminant(poly, x) == disc
        assert check_quartic(a, b, c) == expected
        if expected in {"V4", "A4"}:
            for prime in s.primerange(2, 98):
                if disc % prime:
                    assert not s.Poly(poly, modulus=prime).is_irreducible

    counts = Counter()
    for a, b, c in product(range(-8, 6), range(-5, 6), range(-4, 5)):
        if s.Poly(x**4+a*x**2+b*x+c, x).is_irreducible:
            counts[check_quartic(a, b, c)] += 1
    assert counts == {"A4": 2, "C4": 2, "D4": 100, "S4": 884, "V4": 17}
    print("Siete cuárticas modelo y clasificación en la malla:", sum(counts.values()), sorted(counts.items()))


def binary_polynomial(bits):
    return s.Poly.from_list([int(d) for d in bin(bits)[2:]], x, modulus=2)


def product_mod(left, right, modulus):
    """Multiply binary polynomials in the quotient by an irreducible modulus."""
    result = 0
    while right:
        if right & 1:
            result ^= left
        right >>= 1
        left <<= 1
        if left.bit_length() == modulus.bit_length():
            left ^= modulus
    return result


def verify_berlekamp():
    moduli = (0, 0b11, 0b111, 0b1011, 0b10011, 0b100101, 0b1000011)
    for modulus in moduli[1:]:
        assert binary_polynomial(modulus).is_irreducible
    checked = 0
    for degree in range(2, 7):
        for bits in range(1 << degree, 1 << (degree+1)):
            poly = binary_polynomial(bits)
            factors = poly.factor_list()[1]
            if any(m > 1 for _, m in factors):
                continue
            extension = lcm(*(factor.degree() for factor, _ in factors))
            modulus = moduli[extension]
            field = range(1 << extension)
            roots = []
            for value in field:
                image = 0
                for digit in poly.all_coeffs():
                    image = product_mod(image, value, modulus) ^ int(digit)
                if image == 0:
                    roots.append(value)
            assert len(roots) == degree
            b = 0
            for alpha, beta in combinations(roots, 2):
                inv = next(v for v in field if product_mod(v, alpha ^ beta, modulus) == 1)
                b ^= product_mod(alpha, inv, modulus)
            discriminant = product_mod(b, b, modulus) ^ b
            assert discriminant == (degree-len(factors)) % 2
            checked += 1
    assert checked == 62
    return checked


def verify_ramification():
    quintic = x**5-x-1
    for prime, double_root, residual in (
        (19, -6, [x**3 + 7*x**2 - 6*x - 9]),
        (151, -39, [x+9, x**2+64*x+61]),
    ):
        factors = [s.Poly(g, x, modulus=prime) for g in residual]
        assert all(g.is_irreducible for g in factors)
        lifted = (x-double_root)**2 * s.prod(residual)
        assert s.Poly(quintic-lifted, x, modulus=prime).is_zero
        assert s.discriminant(quintic, x) % prime**2 != 0
    assert s.discriminant(quintic, x) == 19*151


def verify_quadratic_counts():
    # Count discriminants independently by the fundamental-discriminant criterion.
    limit = 10000
    square_free = [True]*(limit+1)
    square_free[0] = False
    for d in range(2, isqrt(limit)+1):
        for multiple in range(d*d, limit+1, d*d):
            square_free[multiple] = False
    for sign in (-1, 1):
        from_fields = set()
        fundamental = set()
        for absolute in range(1, limit+1):
            d = sign*absolute
            if square_free[absolute] and d != 1:
                disc = d if d % 4 == 1 else 4*d
                if abs(disc) <= limit:
                    from_fields.add(disc)
            if d != 1 and ((d % 4 == 1 and square_free[absolute]) or
                           (d % 4 == 0 and d//4 % 4 in (2,3) and square_free[absolute//4])):
                fundamental.add(d)
        assert from_fields == fundamental
        print(f"Discriminantes de signo {sign} hasta {limit}: {len(fundamental)}")


if __name__ == "__main__":
    verify_classical_examples()
    verify_quartic_decision()
    print(f"{verify_berlekamp()} polinomios separables verificados en característica dos.")
    verify_ramification()
    verify_quadratic_counts()
