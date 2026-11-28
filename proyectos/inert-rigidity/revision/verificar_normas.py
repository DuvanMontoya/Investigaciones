from math import gcd
from sympy import symbols, simplify, sqrt, primerange

x,k,l = symbols("x k l",positive=True)
y=x*x/l
assert simplify(x*x+y*y-(k+1)*l*y-x*x*(x*x-k*l*l)/l**2)==0
u=(1+sqrt(2))/2
assert simplify(u*u-1-(2*sqrt(2)-1)/4)==0
side = l*sqrt(k*(1+k))
half_base = l*sqrt(k)
height = k*l
area = height*half_base
radius = area/(side+half_base)
circum_y = (1+k)*l/2
assert simplify(circum_y**2-(half_base**2+(height-circum_y)**2))==0
assert simplify(radius-(sqrt(1+k)-1)*l)==0
assert simplify(height-radius-(k+1-sqrt(1+k))*l)==0
centroid_y = 2*height/3
ortho_y = height-half_base**2/height
assert simplify(ortho_y-(3*centroid_y-2*circum_y))==0
assert simplify((ortho_y+circum_y)/2-(3*k-1)*l/4)==0

def valuation(n,p):
    value = 0
    while n%p==0:
        n//=p
        value+=1
    return value
checked=0
for d in range(1,40):
    if any(d%(p*p)==0 for p in primerange(2,8)):
        continue
    primes = list(primerange(3,30))
    for a in range(1,22):
        for b in range(1,20):
            n = a*a+d*b*b
            g = gcd(a,b)
            for p in primes:
                if pow(-d,(p-1)//2,p)==p-1:
                    assert valuation(n,p)==2*valuation(g,p)
                if g==1 and d%p==0:
                    assert valuation(n,p)==int(a%p==0)
            if g==1:
                v=valuation(n,2)
                if d%2==0:
                    assert v==int(a%2==0)
                elif (a+b)%2:
                    assert v==0
                elif d%8==7:
                    assert v>=3
                else:
                    assert v=={1:1,3:2,5:1}[d%8]
            checked+=1
    if d%8==7:
        a=1
        for m in range(3,25):
            choices=[a,a+2**(m-1)]
            vals=[valuation(v*v+d,2) for v in choices]
            assert min(vals)==m and max(vals)>m
            a=choices[vals.index(max(vals))]
print(f"{checked} normas comprobadas, con levantamientos diádicos hasta orden 24.")
