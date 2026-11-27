# Desigualdad Algebraica de Independencia

¿Cuál es la mayor probabilidad de que la suma de dos variables independientes alcance un umbral si conocemos el segundo momento de una y un momento de orden p de la otra?

[Leer el artículo revisado (PDF)](revision/desigualdad_independencia.pdf) · [Fuente LaTeX](revision/desigualdad_independencia.tex)

## Qué está demostrado

- El peor caso se alcanza con dos marginales de a lo sumo dos puntos. La demostración incluye leyes continuas y permite calcular el supremo mediante una maximización sobre un rectángulo.
- Bajo las condiciones de la ecuación (3.4), el máximo se reduce a una variable. Para **p = 1**, el corolario 4.1 obtiene el valor exacto por una raíz cuadrada y una comparación con el extremo del intervalo.
- Para A fijo y B tendiendo a cero, el teorema 5.1 identifica el término principal de la brecha de la cota explícita. Es de cuarto orden para 0 < p < 1. Para p = 1 el teorema exige además 0 < A < 2 − √3.

## Cálculos reproducibles

El verificador reproduce las dos filas de valores exactos y de cotas para A = B = 0,01, compara la raíz por radicales con la solución numérica y contrasta simbólicamente el coeficiente de cuarto orden. [Ejecutar o consultar el verificador](revision/verificar_daoi.py)

## Qué sigue abierto

En el régimen no trivial fuera de las condiciones de la reducción a una variable, queda por obtener una fórmula explícita general para el óptimo. La expresión bidimensional del lema 2.2 sigue disponible. También queda por establecer la prioridad de la fórmula mediante una comparación especializada con la literatura.

[Versión y procedencia](VERSION.md) · [Volver al catálogo](../../README.md)
