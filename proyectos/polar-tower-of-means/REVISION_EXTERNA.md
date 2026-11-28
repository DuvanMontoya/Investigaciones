# Guía para el dictamen de Apolaridad y torre polar de medias

Robert Duan Montoya Cardona · 28 de noviembre de 2026

[Manuscrito revisado](revision/torre_polar.pdf) · [Fuente correspondiente](revision/torre_polar.tex)

## Por dónde empezar

Para dictaminar el aporte dinámico, empezar en la sección 19, por el teorema de cuatro raíces en una circunferencia generalizada. Su prueba obtiene la coordenada del cociente por las cuatro simetrías y reduce la dinámica de todos los críticos a una sola órbita. El lema 19.6 y los teoremas 19.7 y 19.8 están en las páginas impresas 42–43 (hojas 47–48 del PDF). Las secciones anteriores construyen la torre de medias y establecen la covariancia proyectiva que permite trabajar con una forma normal.

Se supone que las cuatro raíces son distintas y que los cambios de coordenadas son transformaciones de Möbius complejas. El parámetro del polinomio depende del orden y de la normalización de las raíces. El invariante **j** identifica la clase de la cuaterna sin ordenar. El tiempo de entrada cuenta las iteraciones necesarias hasta el primer punto que ya pertenece al ciclo.

## Antecedentes y alcance de la contribución

| Antecedente | Relación con el texto |
| --- | --- |
| [Doyle y McMullen, *Solving the Quintic by Iteration*](https://math.dartmouth.edu/~doyle/docs/icos/icos.pdf) | El mapa racional obtenido del diferencial de una forma binaria y su caracterización por puntos fijos y multiplicadores ya figuran aquí. |
| [Pereira, *Differentiators and the Geometry of Polynomials*](https://doi.org/10.1016/S0022-247X(03)00465-7) | El transporte de raíces hacia las raíces de la derivada aplica la mayorización de De Bruijn–Springer. La función convexa recíproca da la comparación de medias armónicas en esta torre. |
| [Gontmacher, Hutz, Jorgenson, Srimani y Xu, teoremas 1.7(3b) y 6.15](https://nyjm.albany.edu/j/2021/27-63p.pdf) | Su familia cúbica coincide por la sustitución b = −a/2. Estudian grafos de puntos racionales para parámetros racionales, con la hipótesis de período indicada en su teorema. Aquí se sigue toda la fibra crítica para parámetros complejos. |
| [Catanese y Sernesi, sección 2](https://arxiv.org/abs/2309.00113) | El mapa tetraédrico también aparece como transformación hessiana del haz de Hesse. El manuscrito escribe el cambio de variable entre las dos fórmulas. |
| [Dujardin y Favre, *Distribution of Rational Maps with a Preperiodic Critical Point*](https://arxiv.org/abs/math/0601612) | La acumulación de parámetros con relaciones críticas se estudia en el marco general de bifurcaciones. Aquí el cálculo local en el parámetro tetraédrico y las tres fibras del cociente determinan el período eventual común y permiten elegir tiempos de entrada crecientes. |

La cuestión de prioridad bibliográfica para los dos enunciados específicos sigue sujeta al dictamen. La identificación exacta de las familias anteriores es importante para valorar el alcance del manuscrito.

## Puntos para verificar

1. **Los tres ciclos.** El mapa intercambia tres pares distintos. Junto a las cuatro raíces fijas, estos puntos agotan los diez puntos fijos de la segunda iteración, contados con multiplicidad. Las tres fibras correspondientes de la coordenada cociente identifican el tiempo de entrada de todos los críticos.
2. **El segundo paso.** La forma normal deja seis parámetros candidatos después de excluir colisiones y entradas anteriores. Dos son polos genuinos de la segunda iteración en la coordenada afín. Los seis dan el mismo invariante j = −108/5. El verificador los comprueba en coordenadas homogéneas sobre el cuerpo cuadrático ℚ(√−15).
3. **La acumulación.** En el parámetro tetraédrico, la órbita cociente llega a un punto fijo de multiplicador −3. La derivada respecto al parámetro del iterado n es 3(−3)ⁿ⁻¹ − 1 para n ≥ 1. Esto impide la normalidad. Montel fuerza el encuentro con alguna de tres fibras fijas en cada entorno. La prueba de finitud a tiempo acotado permite elegir tiempos de entrada que crecen.
4. **La frontera.** Los teoremas clasifican por completo los tiempos cero, uno y dos para el período eventual dos. La acumulación prueba existencia para tiempos no acotados. La lista para cada tiempo mayor y la clasificación de todos los demás períodos quedan abiertas. La existencia de clases que se acumulan tampoco implica una familia continua de parámetros poscríticamente finitos.

## Reproducir y compilar

Con Python y SymPy instalados, ejecutar `python -B reproducir.py` desde la raíz. La reproducción de esta edición se hizo con SymPy 1.14. Los controles abarcan 80 listas de raíces positivas, los cinco sólidos platónicos, 156 pasos del cociente real y los seis parámetros complejos de entrada exacta al segundo paso. Para estos últimos se comprueban los cuatro críticos simples de cada parámetro. La acumulación se justifica mediante la demostración analítica. [Control exacto de las cuaternas](revision/verificar_cuaternas.py)

Para compilar en una copia, ejecutar `pdflatex -interaction=nonstopmode -halt-on-error torre_polar.tex` en `revision/` y repetir hasta estabilizar las referencias. La fuente incluye su bibliografía y sus figuras TikZ. Utiliza los paquetes de TeX Live declarados en el preámbulo, entre ellos pgf-blur, tikz-cd, pgfplots y tcolorbox.

Las nueve huellas cubren los nueve archivos recibidos de la carpeta de procedencia. La copia del manuscrito de julio y su auditoría se conservan en sus carpetas originales. El PDF, el LaTeX y la ficha del 27 de noviembre están en `edicion_2026-11-27/`. [Manifiesto histórico](ORIGINALES.sha256) · [Procedencia](VERSION.md)
