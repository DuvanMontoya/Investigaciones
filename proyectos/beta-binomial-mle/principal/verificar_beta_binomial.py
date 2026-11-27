#!/usr/bin/env python3
"""Certificados exactos del EMV beta-binomial, m=3.

Dependencias: Python >=3.10, sympy>=1.13, mpmath>=1.3.
Ejecutar: python verificar_beta_binomial.py
No se usa un cálculo numérico para justificar una identidad algebraica.
"""
from __future__ import annotations

import json
from pathlib import Path
import sympy as sp
import mpmath as mp

s, x, y = sp.symbols("s x y")
N, t, h, u = sp.symbols("N t h u")


def quinticas(N, t, h, u):
    A = (9*N*t*s**5 + (72*N*t-9*N*h-3*t**2)*s**4
         + (141*N*t-72*N*h+72*N*u-5*t**2+3*t*h)*s**3
         + (90*N*t-141*N*h+216*N*u-2*t**2+5*t*h)*s**2
         + (18*N*t-90*N*h+162*N*u+2*t*h)*s
         + 36*N*u-18*N*h)
    B = (27*N**2*s**5 + (189*N**2+18*N*t-18*N*h-6*t**2)*s**4
         + (450*N**2+30*N*t-63*N*h-10*t**2)*s**3
         + (468*N**2+12*N*t-51*N*h-4*t**2)*s**2
         + (216*N**2-12*N*h)*s + 36*N**2)
    return A, B


def datos(ns):
    a,b,c,d = ns
    return sum(ns), b+2*c+3*d, b+c, b+c+d


def polinomios(N, t, h, u):
    D = s*(s+1)*(s+2)
    H = 3*s**2+6*s+2
    F = sp.expand(D*(t*x**2+(h+2*t)*x+2*u)-N*H*x*(x+1)*(x+2))
    K = (-3*N*(2*s+1)*x**2+s*(3*N*s+2*t*(s+1))*x
         -s*(s+1)*(t*s-h))
    A, B = quinticas(N,t,h,u)
    numerator = (3*N*(2*s+1)*s*A**2
                 -s*(3*N*s+2*t*(s+1))*A*B
                 +(s+1)*(t*s-h)*B**2)
    Q, remainder = sp.div(sp.Poly(numerator,s), sp.Poly(9*N*(2*s+1)**2,s))
    assert remainder.is_zero
    return F, sp.expand(K), sp.expand(A), sp.expand(B), Q.as_expr()


def identidad_generica():
    F,K,A,B,Q = polinomios(N,t,h,u)
    assert sp.degree(Q,s) == 9
    Delta = 3*N*(t-h)-t**2
    assert sp.expand(sp.Poly(Q,s).LC()-3*t*(3*N-t)*Delta) == 0
    assert sp.expand(Q.subs(s,0)+144*h*N**3) == 0
    remainder = sp.rem(F,K,x)
    expected = -(s+1)*(B*x-s*A)/(9*N*(2*s+1)**2)
    assert sp.cancel(remainder-expected) == 0
    Ar,_ = quinticas(N,3*N-t,h,N-u+h)
    assert sp.expand(B-A-Ar) == 0
    assert sp.cancel(K.subs(x,s*A/B)*B**2 + 9*N*s*(2*s+1)**2*Q) == 0
    print("OK: división exacta, grado nueve, recuperación y reflexión genéricas.")
    return Q


def powmod_poly(base, power, modulus):
    """Exponenciación modular binaria exacta en F_p[s]."""
    result = sp.Poly(1,s,modulus=modulus.get_modulus())
    base = base.rem(modulus)
    while power:
        if power & 1:
            result = (result*base).rem(modulus)
        base = (base*base).rem(modulus)
        power //= 2
    return result


def irreducible_rabin(expr, p):
    """Criterio de Rabin; devuelve residuos certificados, sin factorizar."""
    g = sp.Poly(expr,s,modulus=p).monic()
    degree = g.degree()
    z = sp.Poly(s,s,modulus=p)
    frobenius = [z.rem(g)]
    for _ in range(degree):
        frobenius.append(powmod_poly(frobenius[-1],p,g))
    assert (frobenius[degree]-z).rem(g).is_zero
    checks = []
    for prime in sp.factorint(degree):
        k = degree//prime
        gcd = sp.gcd(g,(frobenius[k]-z).rem(g)).monic()
        assert gcd.degree() == 0
        checks.append({"k": k, "gcd": str(gcd.as_expr()),
                       "residuo": str(frobenius[k].as_expr())})
    return {"p":p,"grado":degree,"polinomio":str(g.as_expr()),
            "frobenius_final":str(frobenius[-1].as_expr()),"comprobaciones":checks}


def certificado_galois(Q):
    factors = {
        31: [s**2+8*s-14,
             s**7+4*s**6+4*s**5-6*s**4-3*s**3+7*s**2-14*s+13],
        61: [s+22,
             s**8+11*s**7+7*s**6-5*s**5-2*s**4+7*s**3+5*s**2+11*s-21],
        67: [s**9+3*s**8-5*s**7+30*s**6+7*s**5+2*s**4
             +15*s**3+30*s**2-28*s-6],
    }
    cert = []
    for p, fs in factors.items():
        poly = sp.Poly(Q,s,modulus=p)
        assert poly.degree() == 9
        assert sp.gcd(poly,poly.diff()).degree() == 0
        product = sp.Poly(sp.prod(fs),s,modulus=p)
        assert poly.monic() == product.monic()
        for f in fs:
            cert.append(irreducible_rabin(f,p))
    # Teoría de grupos (explicada en el manuscrito):
    # 9 irreducible => transitivo; ciclo8 => 2-transitivo;
    # (2)(7) elevado a7 => transposición; 2-transitivo + transposición => S9.
    print("OK: certificados mod31 (2,7), mod61 (1,8), mod67 (9): G=S9.")
    return cert


def ejemplo_no_radical(Qgeneric):
    ns = (3,1,2,5)
    values = datos(ns)
    F,K,A,B,Q = polinomios(*values)
    target = (125580*s**9+1661867*s**8+8376364*s**7+20608520*s**6
              +26313868*s**5+14880677*s**4-1955936*s**3
              -7277952*s**2-3558852*s-574992)
    assert sp.expand(Q-target) == 0
    assert sp.expand(Qgeneric.subs(dict(zip((N,t,h,u),values)))-Q) == 0
    A0 = 1980*s**5+14343*s**4+33160*s**3+33655*s**2+15366*s+2574
    B0 = 3267*s**5+23835*s**4+54971*s**3+55985*s**2+25740*s+4356
    assert sp.expand(A-A0) == 0 and sp.expand(B-B0) == 0
    assert all(c>0 for c in sp.Poly(A,s).all_coeffs())
    assert all(c>0 for c in sp.Poly(B-A,s).all_coeffs())
    # Identidad resultante independiente en la parametrización original.
    nn,tt,hh,uu = values
    D=s*(s+1)*(s+2);H=3*s**2+6*s+2
    yr=s-x
    G=sp.expand(D*((3*nn-tt)*yr**2+(hh+2*(3*nn-tt))*yr
                  +2*(nn-uu+hh))-nn*H*yr*(yr+1)*(yr+2))
    assert sp.expand(F+G-(s+2)**2*K)==0
    R=sp.resultant(F,G,x)
    expected=nn**2*s*(s+1)**2*(s+2)**6*H*Q
    assert sp.expand(R-expected)==0
    # Sustitución exacta en ambas ecuaciones, módulo Q.
    for eq in (F,G):
        num=sp.cancel(eq.subs(x,s*A/B)).as_numer_denom()[0]
        assert sp.rem(num,Q,s)==0
    # Descartes y aislamiento racional.
    coeff=sp.Poly(Q,s).all_coeffs()
    signs=[sp.sign(c) for c in coeff if c]
    assert sum(a!=b for a,b in zip(signs,signs[1:]))==1
    lo=sp.Rational(617985048,10**9);hi=sp.Rational(617985049,10**9)
    assert Q.subs(s,lo)<0<Q.subs(s,hi)
    Delta=3*nn*(tt-hh)-tt**2
    assert Delta==161 and hh>0
    cert=certificado_galois(Q)
    mp.mp.dps=90
    fm=sp.lambdify(s,Q,'mpmath')
    root=mp.findroot(fm,(mp.mpf('0.61'),mp.mpf('0.63')))
    am=sp.lambdify(s,s*A/B,'mpmath')
    aa=am(root);bb=root-aa
    den=root*(root+1)*(root+2)
    probs=[bb*(bb+1)*(bb+2)/den,3*aa*bb*(bb+1)/den,
           3*aa*(aa+1)*bb/den,aa*(aa+1)*(aa+2)/den]
    score_a=(ns[1]+ns[2]+ns[3])/aa+(ns[2]+ns[3])/(aa+1)+ns[3]/(aa+2)
    score_b=(ns[0]+ns[1]+ns[2])/bb+(ns[0]+ns[1])/(bb+1)+ns[0]/(bb+2)
    common=nn*(1/root+1/(root+1)+1/(root+2))
    assert abs(score_a-common)<mp.mpf('1e-80')
    assert abs(score_b-common)<mp.mpf('1e-80')
    loglik=sum(n*mp.log(p) for n,p in zip(ns,probs))
    pb=mp.mpf(tt)/(3*nn)
    binprobs=[mp.binomial(3,j)*pb**j*(1-pb)**(3-j) for j in range(4)]
    binloglik=sum(n*mp.log(p) for n,p in zip(ns,binprobs))
    result={"muestra":ns,"Delta":int(Delta),"s":str(root),"alpha":str(aa),
            "beta":str(bb),"p":str(aa/root),"rho":str(1/(1+root)),
            "probabilidades":[str(p) for p in probs],"logL":str(loglik),
            "logL_binomial":str(binloglik),"certificados_modulares":cert}
    print("OK: resultante, sustitución, positividad, aislamiento y scores a 80 decimales.")
    print("s =",mp.nstr(root,32),"alpha =",mp.nstr(aa,32),"beta =",mp.nstr(bb,32))
    return result


def casos_racionales():
    for ns in [(4,3,2,1),(1,2,3,4),(3,2,2,3),(1,1,1,1)]:
        a,b,c,d=map(sp.Integer,ns);nn=a+b+c+d
        den=9*a*d-b*c
        H=(b-c)*(9*a*d+b*c)+6*(b*b*d-a*c*c)
        assert H==0 and den>0
        aa=2*b*(c+3*d)/den;bb=2*c*(3*a+b)/den;ss=aa+bb
        D=ss*(ss+1)*(ss+2)
        probs=[bb*(bb+1)*(bb+2)/D,3*aa*bb*(bb+1)/D,
               3*aa*bb*(aa+1)/D,aa*(aa+1)*(aa+2)/D]
        assert probs==[v/nn for v in (a,b,c,d)]
    print("OK: cuatro subfamilias racionales alcanzan exactamente el máximo multinomial.")


def certificado_serie():
    _,_,_,_,Q=polinomios(*datos((3,1,2,5)))
    center=sp.Rational(31,50); radius=sp.Rational(1,100)
    qs=[sp.diff(Q,s,j).subs(s,center)/sp.factorial(j) for j in range(10)]
    a0=-qs[0]/qs[1]
    aj=[-q/qs[1] for q in qs]
    high=sum(abs(aj[j])*radius**j for j in range(2,10))
    # Rouché para todos |lambda|<=10: una raíz simple dentro del disco.
    assert abs(a0)+10*high<radius
    margin=abs(qs[1])*radius-abs(qs[0])-sum(abs(qs[j])*radius**j for j in range(2,10))
    assert margin==sp.Rational(80079981725446103859,312500000000000)
    print("OK: Rouché y convergencia de la serie local, con parámetro |lambda|<=10.")
    return {"centro":str(center),"radio":str(radius),"a0":str(a0),
            "margen_Rouche":str(margin),"radio_lambda":10,
            "cota_cola_tras_grado_K":"(1/100)*10**(-K-1)/(1-1/10)"}


def main():
    generic=identidad_generica()
    results=ejemplo_no_radical(generic)
    casos_racionales()
    results['certificado_serie']=certificado_serie()
    output=Path(__file__).with_name('certificados_resultados.json')
    output.write_text(json.dumps(results,indent=2,ensure_ascii=False)+"\n",encoding='utf-8')
    print("Certificados exactos y valores numéricos:",output.name)


if __name__=='__main__':
    main()
