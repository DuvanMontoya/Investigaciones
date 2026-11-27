"""Ejemplo rápido en terminal: 2 linajes exactos, diferentes en punto flotante."""
from fractions import Fraction
import numpy as np
from histonumeros import H, distance

A = (H.const(10**16) + 1) - 10**16
B = (H.const(10**16) - 10**16) + 1
x = np.array([0.0])
for name, tree in [('A', A), ('B', B)]:
    print(f'{name} = {tree.render()}')
    print('  resultado exacto:', tree.exact(Fraction(0)))
    print('  resultado float64:', tree.eval64(x)[0])
    print('  nodos:', tree.size())
    print('  fragilidad R:', tree.fragility(x)[0])
print('Distancia empírica:', distance(A.eval64(x), B.eval64(x)))

X = H.var()
G_directo = X*X - 1
G_factorizado = (X - 1) * (X + 1)
G_desplazado = ((X*X) + 2**50) - (2**50 + 1)
entrada = np.array([1.0 + 2**-52])
print('\nTres historias de x²-1 en x=1+2^-52:')
for name, tree in [('directo',G_directo),('factorizado',G_factorizado),('desplazado',G_desplazado)]:
    print(f'{name:12s}: exacto={tree.exact(Fraction.from_float(float(entrada[0])))}; float64={tree.eval64(entrada)[0]}')
