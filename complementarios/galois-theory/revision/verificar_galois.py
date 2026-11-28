from itertools import combinations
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
    print(f"{verify_berlekamp()} polinomios separables verificados en característica dos.")
    verify_ramification()
    verify_quadratic_counts()
