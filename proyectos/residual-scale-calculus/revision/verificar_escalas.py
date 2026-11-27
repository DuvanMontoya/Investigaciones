import sympy as s

# En t=2^j, los monomios de exponentes positivos se convierten en potencias
# de bases mayores que uno. Los coeficientes pueden tener signos opuestos.
z = s.symbols("z")
for bases, weights, constant in [([2],[3],-1),([2,4],[3,-2],5),([2,4,8],[-2,7,1],-3)]:
    n=len(bases)
    y=[constant+sum(w*b**j for w,b in zip(weights,bases)) for j in range(2*n+1)]
    d=[b-a for a,b in zip(y,y[1:])]
    H=s.Matrix(n,n,lambda i,j:d[i+j])
    coeff=H.inv()*s.Matrix([-d[n+i] for i in range(n)])
    polynomial=z**n+sum(c*z**j for j,c in enumerate(coeff))
    assert s.expand(polynomial-s.prod(z-b for b in bases))==0
    V=s.Matrix(n,n,lambda i,j:bases[j]**i)
    recovered=V.inv()*s.Matrix(d[:n])
    assert [v/(b-1) for v,b in zip(recovered,bases)]==weights
    assert y[0]-sum(weights)==constant
t=s.symbols("t",positive=True)
original=t+s.Rational(1,2)-s.sqrt(1+4*t)/2
assert s.limit(original-t+s.sqrt(t),t,s.oo)==s.Rational(1,2)
assert s.expand((t+1/t)*t)==t**2+1
print("Reconstrucción exacta, cambio de escala y producto con resto comprobados.")
