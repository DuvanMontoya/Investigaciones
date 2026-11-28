from itertools import product

import numpy as np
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


# La misma ventana de 2n muestras admite dos espectros disjuntos.
for n in range(1, 7):
    nodes = list(range(1, 2*n+2))
    barycentric = [s.Rational(1, s.prod(u-v for v in nodes if u != v)) for u in nodes]
    for k in range(2*n+1):
        assert sum(w*u**k for w, u in zip(barycentric, nodes)) == int(k == 2*n)

logarithmic_scale = t + s.log(t)
assert s.limit(logarithmic_scale / t, t, s.oo) == 1
assert s.limit(t-logarithmic_scale+s.log(logarithmic_scale), t, s.oo) == 0

# El filtro de desplazamientos fija el residuo constante y anula ambas potencias.
def shift_filter(expr, node):
    return (node*expr-expr.subs(t, 2*t))/(node-1)


filtered = shift_filter(shift_filter(5+3*t-2*t**2+1/t, 2), 4)
assert s.simplify(filtered-5) == s.Rational(7, 4)/t


def check_noise(nodes, amplitudes, offset, max_order, resolution):
    """Comprueba cada patrón extremo de errores de la ventana finita."""
    nodes = np.array(nodes, dtype=float)
    amplitudes = np.array(amplitudes, dtype=float)
    weights = amplitudes*(nodes-1)
    order = len(nodes)
    exponents = np.arange(2*max_order+1)
    signal = offset + (nodes**exponents[:, None]) @ amplitudes
    upper, above_one, separation = 5, 0.5, 1
    minimum_weight = min(abs(weights), default=1)
    threshold = 2*max_order*resolution
    size_constant = ((1+upper)/separation)**(max_order-1)
    assert 2*threshold < minimum_weight/(max_order*size_constant**2)
    for signs in product((-1, 1), repeat=len(signal)):
        readings = signal + resolution*np.array(signs)
        differences = np.diff(readings)
        square = np.arange(max_order)
        hankel = differences[square[:, None]+square]
        assert np.count_nonzero(np.linalg.svd(hankel, compute_uv=False) > threshold) == order
        if order == 0:
            assert abs(readings[0]-offset) <= 1.00001*resolution
            continue
        indices = np.arange(order)
        places = indices[:, None]+indices
        pencil = np.linalg.solve(differences[places], differences[places+1])
        eigenvalues = np.linalg.eigvals(pencil)
        assert np.all(eigenvalues.imag == 0)
        fitted_nodes = np.sort(eigenvalues.real)
        assert np.all(fitted_nodes > 1)
        constant = ((1+upper)/separation)**(order-1)
        eta = 2*order**2*constant**2*resolution
        radius = (1+upper)*eta/(minimum_weight-eta)
        assert 0 < radius < min(above_one, separation/2)
        assert max(abs(fitted_nodes-nodes)) <= radius
        assert max(abs(np.log(fitted_nodes)-np.log(nodes))) <= radius
        vandermonde = fitted_nodes**indices[:, None]
        fitted_weights = np.linalg.solve(vandermonde, differences[:order])
        slope = (order-1)*(upper+radius)**(order-2) if order > 1 else 0
        bound = ((1+upper+radius)/(separation-2*radius))**(order-1)
        bound *= 2*resolution+slope*radius*sum(abs(weights))
        assert max(abs(fitted_weights-weights)) <= bound
        fitted_amplitudes = fitted_weights/(fitted_nodes-1)
        amplitude_bound = (bound+abs(amplitudes)*radius)/(above_one-radius)
        assert np.all(abs(fitted_amplitudes-amplitudes) <= amplitude_bound)
        assert abs(readings[0]-sum(fitted_amplitudes)-offset) <= resolution+sum(amplitude_bound)
    return 2**len(signal)


checks = sum([
    check_noise([], [], 0.25, 1, 1e-8),
    check_noise([1.5], [-3], 0.25, 2, 1e-8),
    check_noise([2, 4], [3, -2], 5, 3, 1e-8),
    check_noise([1.5, 3, 5], [-2, 7, 1], -3, 3, 1e-8),
    check_noise([1.5, 2.5, 3.5, 4.5], [1, -2, 2, 1], 2, 4, 1e-9),
])
print(f"Orden, nodos, amplitudes y constante comprobados en {checks} patrones extremos de ruido.")
