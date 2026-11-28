# Expresibilidad exacta del EMV de la binomial negativa

Inferencia estadística · Manuscrito y verificador

¿Puede expresarse el estimador de máxima verosimilitud del parámetro de dispersión mediante funciones conocidas? La serie parte de la ecuación de verosimilitud y estudia qué clases de expresiones admite su inversa.

## Resultados demostrados y comprobados

La continuación revisada prueba la simplicidad de la raíz física para cada composición fija θ en [1/2, 1) con media estrictamente sobredispersa. Da una EDO racional para toda esa familia. La obstrucción liouvilliana se refiere a gérmenes analíticos en la media. La prueba de no holonomicidad utiliza la ramificación de la continuación compleja. Para la muestra (0, 0, 2), el verificador encierra la raíz entre dos racionales separados por 10⁻³².

## Qué determinan la media y la varianza

Con media y varianza empíricas fijas en sobredispersión, el artículo identifica el único histograma que minimiza el estimador. Su masa positiva se concentra en los dos enteros adyacentes al cociente entre el segundo momento y la media. El supremo es infinito. Una familia explícita conserva exactamente ambos momentos mientras el estimador crece linealmente con el mayor conteo de la muestra.

La edición extiende la integral real a cualquier soporte finito con media positiva a lo sumo uno. Con N puntos medios en cada tramo, el error absoluto es a lo sumo T/(2N), donde T es el extremo del soporte de la medida de integración. En la frontera de Poisson da una cota inferior óptima para cada media límite, sin acotar el mayor conteo. La medida de colas reescaladas determina todos los límites del estimador multiplicado por la mitad del exceso de varianza. Si la medida límite tiene masa de al menos uno en infinito, el producto diverge. Por debajo de ese umbral, una ecuación monótona determina el límite finito. La revisión contrasta la fórmula en histogramas racionales con conteos extremos simultáneos en dos escalas. [Fundamentos revisados](revision/fundamentos.pdf) · [Verificador de extremos, fase y colas](revision/verificar_fase_y_colas.py)

## Cuestiones abiertas

Queda abierta la representación por otras funciones especiales, incluida una reducción a Lambert W. El argumento de continuidad requiere una fórmula regular sobre las frecuencias normalizadas. La revisión cubre la continuación del 28 de octubre y la nota de cuadratura del 20. En esta última, una sucesión racional reduce el extremo superior sin perder el estimador. Para (0, 0, 2) pasa de 6 a 2 y después a 5/4. Setenta refinamientos se contrastaron con siete intervalos certificados. El criterio de colas caracteriza el límite reescalado. Queda abierta la tasa exacta de divergencia para medidas generales que alcanzan el umbral de masa uno. Se cotejaron también las 2937 coordenadas de las 18 series gráficas del tratado con el LaTeX.

[Fundamentos revisados, PDF](revision/fundamentos.pdf) · [LaTeX](revision/fundamentos.tex) · [Verificador de la frontera y de las dos escalas](revision/verificar_frontera.py)

[Cuadratura revisada, PDF](revision/cuadratura_global.pdf) · [LaTeX](revision/cuadratura_global.tex) · [Verificador racional](revision/verificar_extremos.py)

[Leer la edición revisada](revision/continuacion_emv_binomial_negativa.pdf) · [Fuente LaTeX](revision/continuacion_emv_binomial_negativa.tex) · [Verificación de la revisión](revision/verificar_continuacion.py)

## Lectura científica

La continuación de octubre y la nota computacional responden a preguntas diferentes. La nota comprueba identidades y compara dos cálculos de la raíz para cinco muestras. La continuación delimita la clase funcional a la que se refiere la obstrucción.

## Material de la edición de origen

- [Leer PDF](principal/continuacion_emv_binomial_negativa.pdf)
- [Fuente LaTeX](principal/continuacion_emv_binomial_negativa.tex)
- [Tratado base](fundamentos/binomial_negativa_investigacion.tex)
- [Nota de cuadratura](cuadratura_global/nota_cuadratura_global.pdf)
- [Verificador de identidades](verificacion_obstruccion/verificacion_emv.py)
- [Reproducción local](reproduccion_local/README.md)

## Versión conservada

2026-10-28

Continuación del 28 de octubre: último resultado formal localizado. Se conserva el tratado base (copia del 22 de octubre idéntica a la del 17) y la nota de cuadratura del 20 porque aportan teoría y resultados complementarios, no son duplicados de la continuación.

## Resultado reproducido

El verificador de la nota de octubre reprodujo las identidades simbólicas y los cinco ejemplos archivados. [Consultar la comparación y el comando](reproduccion_local/README.md).

[Ficha de procedencia de la versión](VERSION.md) · [Volver al perfil científico](../../README.md)
