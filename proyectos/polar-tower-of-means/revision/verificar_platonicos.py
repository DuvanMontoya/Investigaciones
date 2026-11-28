import sympy as sp

z = sp.symbols("z")
def poly(expr):
    return sp.Poly(expr,z,domain=sp.QQ)

def homogeneous(P, degree, x, y, modulus):
    xp,yp = [poly(1)],[poly(1)]
    for _ in range(degree):
        xp.append((xp[-1]*x)%modulus)
        yp.append((yp[-1]*y)%modulus)
    terms = poly(0)
    for i in range(degree+1):
        c = P.nth(i)
        if c:
            terms = (terms+c*xp[i]*yp[degree-i])%modulus
    return terms

cases = [
    ("tetraedro",z**3-1,4,4,2,True),
    ("octaedro",z**5-z,6,8,2,False),
    ("cubo",z**8+14*z**4+1,8,6,3,False),
    ("icosaedro",z*(z**10+11*z**5-1),12,20,2,False),
    ("dodecaedro",z**20-228*z**15+494*z**10+228*z**5+1,20,12,4,False),
]
for name,expr,n,centers,local,fixed_image in cases:
    P = poly(expr)
    N = poly(z)*P.diff()-n*P
    D = P.diff()
    degree = n-1
    assert max(N.degree(),D.degree())==degree and N.gcd(D).degree()==0
    W = N.diff()*D-N*D.diff()
    _,factors = W.sqf_list()
    assert all(mult==local-1 for _,mult in factors)
    crit = W.sqf_part()
    at_infinity = 2*degree-2-W.degree()
    assert at_infinity in (0,local-1)
    assert crit.degree()+int(at_infinity>0)==centers
    A = homogeneous(N,degree,N,D,crit)
    B = homogeneous(D,degree,N,D,crit)
    det = A*D-B*N if fixed_image else A-B*poly(z)
    assert (det%crit).is_zero
    if at_infinity:
        x,y = N.nth(degree),D.nth(degree)
        def apply(P):
            return sum(P.nth(i)*x**i*y**(degree-i) for i in range(degree+1))
        assert (apply(N)*y-apply(D)*x if fixed_image else apply(D))==0
    print(f"{name}: {centers} centros, grado local {local}")
