# Órbitas afines de polígonos anidados

Al sustituir cada vértice por el punto medio del lado siguiente, ¿a qué ritmo converge el polígono y qué forma se observa al ampliar las últimas iteraciones?

[Leer la edición revisada (PDF)](revision/orbitas_poligonales.pdf) · [Fuente LaTeX](revision/orbitas_poligonales.tex)

## Qué está demostrado

- Todos los vértices convergen al baricentro. Para un polígono de n vértices, el factor óptimo por paso en la norma cuadrática centrada es **cos(π/n)**. El polígono regular alcanza la igualdad.
- Una identidad de Fourier da el área orientada en cada iteración. En los triángulos queda un cuarto del área anterior. En los cuadriláteros queda la mitad.
- Después de centrar y reescalar por el módulo del primer modo presente, el artículo describe el límite para cada fase de la órbita. Puede resultar una elipse degenerada y pueden repetirse vértices. El modo alternante de un polígono par desaparece en el primer paso.

## Verificación

El experimento original comprueba el baricentro de 24 polígonos y la razón triangular. El segundo compara ocho iteraciones directas en 56 polígonos con las fórmulas de Fourier, área orientada y contracción. [Experimento original](principal/src/content/articles/geometria-dinamica/code/verification.py) · [Verificador espectral](revision/verificar_espectro.py)

## Qué sigue abierto

El artículo resuelve la iteración de puntos medios con orden cíclico fijo. La clasificación para pesos que dependen del vértice y del paso exige un análisis adicional. La correspondencia documental con la investigación pendiente 17 sigue sin confirmar.

[Versión y procedencia](VERSION.md) · [Volver al catálogo](../../README.md)
