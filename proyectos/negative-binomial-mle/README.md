# Expresibilidad exacta del EMV de la binomial negativa

Inferencia estadística · Edición para revisión externa del 28 de noviembre de 2026

[PDF revisado, 8 páginas](revision/continuacion_emv_binomial_negativa.pdf) · [Fuente LaTeX](revision/continuacion_emv_binomial_negativa.tex) · [Guía de revisión y antecedentes](REVISION_EXTERNA.md)

## Resultados demostrados

Con una composición fija de conteos positivos, soporte finito y algún conteo de al menos dos, los dos estimadores —el tamaño r y la probabilidad p— son funciones no liouvillianas de la media en los gérmenes regulares del máximo interior. Para los histogramas en {0,1,2} con proporción positiva de doses, la continuación compleja de ambos estimadores tiene infinitos valores de ramificación. Esto excluye una ecuación diferencial lineal con coeficientes polinómicos para cualquiera de los dos.

La rama física queda determinada por una ecuación diferencial racional de primer orden. Al aproximarse a la frontera de Poisson con composición fija, el artículo calcula el coeficiente de divergencia de r y la tasa a la que p tiende a uno. Para la muestra (0,0,2), dos racionales a distancia 10⁻³² encierran la raíz. La existencia y unicidad en sobredispersión tienen antecedentes en Simonsen y su corrección de 1980. [Bandara, Gill y Mitra](https://doi.org/10.1016/j.spl.2019.01.009)

## Qué determinan la media y la varianza

Con media y varianza empíricas fijas en sobredispersión, el artículo identifica el único histograma que minimiza el estimador. Su masa positiva se concentra en los dos enteros adyacentes al cociente entre el segundo momento y la media. El supremo es infinito. Una familia explícita conserva exactamente ambos momentos mientras el estimador crece linealmente con el mayor conteo de la muestra.

La edición extiende la integral real a cualquier soporte finito con media positiva a lo sumo uno. Con N puntos medios en cada tramo, el error absoluto es a lo sumo T/(2N), donde T es el extremo del soporte de la medida de integración. En la frontera de Poisson da una cota inferior óptima para cada media límite, sin acotar el mayor conteo. La medida de colas reescaladas determina todos los límites del estimador multiplicado por la mitad del exceso de varianza. Si la medida límite tiene masa de al menos uno en infinito, el producto diverge. Por debajo de ese umbral, una ecuación monótona determina el límite finito. La revisión contrasta la fórmula en histogramas racionales con conteos extremos simultáneos en dos escalas. [Fundamentos revisados](revision/fundamentos.pdf) · [Verificador de extremos, fase y colas](revision/verificar_fase_y_colas.py)

## Cuestiones abiertas

Quedan abiertas una fórmula finita con Lambert W u otras funciones especiales especificadas y la no holonomicidad para composiciones con conteos mayores que dos. La obstrucción funcional trata la dependencia respecto de la media. La naturaleza aritmética de una estimación aislada y la prioridad de esta aplicación siguen sin establecerse. En el estudio complementario de colas permanece abierta la tasa de divergencia para medidas generales con masa uno en infinito.

## Reproducción

Seis verificadores cotejan las identidades y el certificado archivado. El control de ramificación verifica el cambio de escala por álgebra exacta y reproduce nueve puntos críticos complejos como ilustración numérica. La demostración de infinitud está en el manuscrito. [Ejecutar los controles](reproducir.py) · [Control de ramificación](revision/verificar_ramificacion.py) · [Huellas de los 29 archivos históricos](ORIGINALES.sha256)

[Fundamentos revisados, PDF](revision/fundamentos.pdf) · [LaTeX](revision/fundamentos.tex) · [Verificador de la frontera y de las dos escalas](revision/verificar_frontera.py)

[Cuadratura revisada, PDF](revision/cuadratura_global.pdf) · [LaTeX](revision/cuadratura_global.tex) · [Verificador racional](revision/verificar_extremos.py)

[Verificación del encierro racional](revision/verificar_continuacion.py)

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
