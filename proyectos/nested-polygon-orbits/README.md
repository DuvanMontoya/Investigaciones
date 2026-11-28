# Órbitas afines de polígonos anidados

Al sustituir cada vértice por el punto medio del lado siguiente, ¿a qué ritmo converge el polígono y qué forma se observa al ampliar las últimas iteraciones?

[Leer la edición revisada (PDF)](revision/orbitas_poligonales.pdf) · [Fuente LaTeX](revision/orbitas_poligonales.tex)

## Qué está demostrado

- Todos los vértices convergen al baricentro. Para un polígono de n vértices, el factor óptimo por paso en la norma cuadrática centrada es **cos(π/n)**. El polígono regular alcanza la igualdad.
- Una identidad de Fourier da el área orientada en cada iteración. En los triángulos queda un cuarto del área anterior. En los cuadriláteros queda la mitad.
- Después de centrar y reescalar por el módulo del primer modo presente, el artículo describe el límite para cada fase de la órbita. Puede resultar una elipse degenerada y pueden repetirse vértices. El modo alternante de un polígono par desaparece en el primer paso.

## Pesos variables

- Si cada peso se mantiene entre η y 1−η, el primer bloque que contrae todo diámetro tiene ⌊n/2⌋ pasos. El artículo calcula el mejor factor uniforme para ese bloque y da configuraciones que alcanzan la igualdad.
- Para pesos distintos por vértice y fijos en el tiempo, el punto límite es el promedio con coeficientes proporcionales a los inversos de los pesos. Para triángulos con pesos arbitrarios, se da el factor exacto de área orientada.
- Si en cada paso todos los lados usan un peso común wₖ, toda configuración converge al baricentro si y solo si la suma de wₖ(1−wₖ) diverge. Se calculan los perfiles reescalados a partir de la fase del modo dominante.

## Verificación

El experimento original comprueba el baricentro de 24 polígonos y la razón triangular. El segundo compara ocho iteraciones directas en 56 polígonos con las fórmulas de Fourier. También comprueba 56 bloques con pesos variables, 14 casos de peso común temporal y 125 factores triangulares exactos. [Experimento original](principal/src/content/articles/geometria-dinamica/code/verification.py) · [Verificador espectral](revision/verificar_espectro.py)

## Qué sigue abierto

Cuando el peso cambia a la vez con el vértice y con el paso, queda abierta la clasificación de las formas reescaladas y la tasa asintótica óptima. El resultado de contracción óptima se refiere al primer bloque de ⌊n/2⌋ pasos. La correspondencia documental con la investigación pendiente 17 sigue sin confirmar.

[Versión y procedencia](VERSION.md) · [Volver al catálogo](../../README.md)
