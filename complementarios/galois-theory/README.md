# Teoría de Galois: fundamentos y frontera

Álgebra · Revisión del 27 de noviembre de 2026

[Leer el PDF](revision/galois.pdf) · [Fuente LaTeX](revision/galois.tex) · [Verificador](revision/verificar_galois.py)

## Qué está demostrado

La resolvente cúbica y el discriminante clasifican las cuárticas irreducibles salvo el caso ambiguo entre C₄ y D₄. La revisión completa la clasificación con una prueba cuadrática en el cuerpo base. Deduce la prueba a partir de la acción sobre dos pares de raíces y da ejemplos de los cinco grupos transitivos. El verificador comparó el criterio con el grupo calculado por SymPy en 1005 cuárticas irreducibles. Para los ejemplos con grupos V₄ y A₄ se demuestra además que la reducción es reducible en todo primo que no divide el discriminante.

La revisión hace explícitos el paso del Frobenius residual al tipo de ciclo y la construcción por radicales de cada extensión cíclica al adjuntar raíces de la unidad. Se conserva el signo corregido del discriminante de xⁿ−a en grado par y el certificado de irreducibilidad módulo 3 de x⁵−x−1. El índice analítico vuelve a generarse al compilar.

En característica dos, el discriminante ordinario de un polinomio separable siempre es cuadrado. La revisión demuestra el criterio de Berlekamp que detecta las permutaciones impares y lo aplica a dos cúbicas con grupos distintos. La prueba de x³ + tx + t sobre 𝔽₂(t) da S₃ usando el polo simple de t + 1. Se contrastaron todos los 62 polinomios mónicos separables de grados dos a seis sobre 𝔽₂.

Para x⁵ − x − 1, el campo de una raíz tiene discriminante 2869. Su clausura de Galois tiene discriminante absoluto 2869⁶⁰. La factorización en 19 y 151 identifica los dos grupos de descomposición y la inercia. En el capítulo de conteo, una demostración por inversión de Möbius da la constante 6/π² para los campos cuadráticos sobre ℚ.

## Qué sigue abierto

La exposición sobre el problema inverso y las conjeturas de conteo recoge preguntas de la literatura. Los ejemplos y certificados no demuestran esas conjeturas. El recuento de extensiones ahora indica la acción de permutación y la norma del ideal discriminante exigidas.

## Material de trabajo

- [Leer PDF](principal/Teoria_de_Galois_Frontera_Robert_Duan_Montoya_Cardona.pdf)
- [Fuente LaTeX](principal/Teoria_de_Galois_Frontera_Robert_Duan_Montoya_Cardona.tex)

## Versión conservada

2026-07-28

Monografía académica, no artículo de investigación original certificado.

[Ficha de procedencia de la versión](VERSION.md) · [Volver al perfil científico](../../README.md)
