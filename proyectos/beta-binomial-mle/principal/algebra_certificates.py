"""Exact certificates for beta-binomial m=3 likelihood elimination.

Run: python algebra_certificates.py
Dependencies: Python 3, SymPy >= 1.12. No floating-point assertions.
Names: n=(n0,n1,n2,n3), N=sum(n), t=sum(x*n[x]),
       h=n1+n2, u=N-n0, s=alpha+beta, x=alpha.
This module proves polynomial identities. Statistical existence/uniqueness
and the group-theoretic argument are separate mathematical proofs.
"""
import sympy as sp

s, x, N, t, h, u = sp.symbols('s x N t h u')


def compact_polynomials(N=N, t=t, h=h, u=u, s=s):
    A = (9*N*t*s**5
         +(72*N*t-9*N*h-3*t**2)*s**4
         +(141*N*t-72*N*h+72*N*u-5*t**2+3*t*h)*s**3
         +(90*N*t-141*N*h+216*N*u-2*t**2+5*t*h)*s**2
         +(18*N*t-90*N*h+162*N*u+2*t*h)*s
         -18*N*h+36*N*u)
    B = (27*N**2*s**5
         +(189*N**2+18*N*t-18*N*h-6*t**2)*s**4
         +(450*N**2+30*N*t-63*N*h-10*t**2)*s**3
         +(468*N**2+12*N*t-51*N*h-4*t**2)*s**2
         +(216*N**2-12*N*h)*s+36*N**2)
    numerator = (3*N*(2*s+1)*s*A**2
                 -s*(3*N*s+2*t*(s+1))*A*B
                 +(s+1)*(t*s-h)*B**2)
    quotient, remainder = sp.div(sp.Poly(numerator,s),
                                 sp.Poly(9*N*(2*s+1)**2,s))
    assert remainder.is_zero
    return A, B, quotient.as_expr()


def score_polynomials(N=N, t=t, h=h, u=u, s=s, x=x):
    D = s*(s+1)*(s+2)
    H = 3*s**2+6*s+2
    F = D*(t*x**2+(2*t+h)*x+2*u)-N*H*x*(x+1)*(x+2)
    y = s-x
    G = D*((3*N-t)*y**2+(2*(3*N-t)+h)*y+2*(N-u+h)) \
        -N*H*y*(y+1)*(y+2)
    K = (-3*N*(2*s+1)*x**2+s*(3*N*s+2*t*(s+1))*x
         -s*(s+1)*(t*s-h))
    return F,G,K


def verify_generic():
    A,B,Q = compact_polynomials()
    F,G,K = score_polynomials()
    assert sp.expand(F+G-(s+2)**2*K)==0
    # Pseudodivision identity: no division by a quantity that may vanish.
    rem = sp.prem(sp.Poly(F,x),sp.Poly(K,x)).as_expr()
    assert sp.expand(rem-N*(s+1)*(s*A-B*x))==0
    assert sp.expand(B-A-A.subs({t:3*N-t,u:N-u+h},simultaneous=True))==0
    P=sp.Poly(Q,s)
    assert P.degree()==9
    assert sp.expand(P.LC()-3*t*(3*N-t)*(3*N*(t-h)-t**2))==0
    assert P.TC()==-144*N**3*h
    # Independent elimination, using a Sylvester resultant.
    R=sp.resultant(F,G,x)
    assert sp.expand(R-N**2*s*(s+1)**2*(s+2)**6*(3*s**2+6*s+2)*Q)==0
    print('Generic identities: F+G, pseudodivision, positive-reflection, degree, resultant: PASS')
    # Symmetric sample factorization.
    a,b=sp.symbols('a b')
    quartic=(9*(a+b)*s**4+(63*a+57*b)*s**3+(126*a+108*b)*s**2
             +(96*a+88*b)*s+24*(a+b))
    assert sp.expand(Q.subs({N:2*(a+b),t:3*(a+b),h:2*b,u:a+2*b})
                     -(a+b)*((3*a-b)*s-4*b)*quartic**2)==0
    print('Symmetric factorization: PASS')
    return A,B,Q


def verify_specialization():
    sample=(3,1,2,5)
    Nv=sum(sample);tv=sum(j*sample[j] for j in range(4));hv=sample[1]+sample[2];uv=Nv-sample[0]
    A,B,Q=compact_polynomials(Nv,tv,hv,uv)
    Q_expected=(125580*s**9+1661867*s**8+8376364*s**7+20608520*s**6
                +26313868*s**5+14880677*s**4-1955936*s**3-7277952*s**2
                -3558852*s-574992)
    assert sp.expand(Q-Q_expected)==0
    # Prove all roots avoid forbidden denominator factors, and are simple.
    forbidden=[B,s,s+1,s+2,2*s+1,3*s*s+6*s+2,A,B-A,
               s*A+B,s*A+2*B,s*(B-A)+B,s*(B-A)+2*B]
    for f in forbidden: assert sp.gcd(Q,f)==1
    assert sp.gcd(Q,sp.diff(Q,s))==1
    assert sp.Poly(Q,s).count_roots(0,sp.oo)==1
    F,G,K=score_polynomials(Nv,tv,hv,uv)
    for f in (F,G):
        num=sp.fraction(sp.cancel(f.subs(x,s*A/B)))[0]
        assert sp.rem(sp.Poly(num,s),sp.Poly(Q,s)).is_zero
    # Factorization patterns used by the separate S9 proof.
    patterns={67:[9],61:[1,8],31:[2,7]}
    for p,degrees in patterns.items():
        factors=sp.factor_list(Q,s,modulus=p)[1]
        assert sorted(sp.degree(f,s) for f,e in factors)==degrees
        assert all(e==1 for f,e in factors)
        print('mod',p,':',factors)
    print('Specialization, recovery, forbidden poles, simple roots and one positive root: PASS')


def verify_cubic_inverse():
    a,b=sp.symbols('alpha beta')
    den=(a+b)*(a+b+1)*(a+b+2)
    q=[b*(b+1)*(b+2)/den,3*a*b*(b+1)/den,
       3*a*b*(a+1)/den,a*(a+1)*(a+2)/den]
    q0,q1,q2,q3=q
    H=9*q0*q1*q3-6*q0*q2*q2-9*q0*q2*q3+q1*q1*q2+6*q1*q1*q3-q1*q2*q2
    D=9*q0*q3-q1*q2
    assert sp.cancel(H)==0
    assert sp.cancel(2*q1*(q2+3*q3)/D-a)==0
    assert sp.cancel(2*q2*(3*q0+q1)/D-b)==0
    print('Cubic surface and rational inverse: PASS')


if __name__=='__main__':
    verify_generic()
    verify_specialization()
    verify_cubic_inverse()
