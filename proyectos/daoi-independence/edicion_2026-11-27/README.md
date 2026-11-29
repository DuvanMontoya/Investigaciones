# Desigualdad Algebraica de Independencia

¿Cuál es la mayor probabilidad de que la suma de dos variables independientes alcance un umbral si conocemos el segundo momento de una y un momento de orden p de la otra?

[Leer el artículo revisado (PDF)](revision/desigualdad_independencia.pdf) · [Fuente LaTeX](revision/desigualdad_independencia.tex)

## Qué está demostrado

- El peor caso se alcanza con dos marginales de a lo sumo dos puntos. La demostración incluye leyes continuas y permite calcular el supremo mediante una maximización sobre un rectángulo.
- Bajo las condiciones de la ecuación (3.4), el máximo se reduce a una variable. Para **p = 1**, el corolario 4.1 obtiene el valor exacto por una raíz cuadrada y una comparación con el extremo del intervalo.
- Para A fijo y B tendiendo a cero, el teorema 5.1 identifica el término principal de la brecha de la cota explícita. Es de cuarto orden para 0 < p < 1. Para p = 1 el umbral exacto es A = 1/3. Por debajo domina la rama interior con brecha de cuarto orden. En el umbral y por encima, el óptimo para B pequeño es A/(1 − B)².

## Óptimo global y fórmulas por radicales

El teorema de la lista global elimina las restricciones técnicas de la mayorante. Para cualquier 0 < p ≤ 1 se comparan dos valores de borde y, cuando existe, un solo punto crítico interior identificado en un intervalo de monotonía estricta. Cada candidato corresponde a marginales explícitas.

Si p = a/b es racional en términos reducidos, el candidato interior y el valor del óptimo en esa región tienen grado a+b y grupo de Galois geométrico Sₐ₊ᵦ. La clasificación da fórmulas por radicales y comparaciones para **p = 1, 1/2 y 1/3**. Para los demás exponentes racionales hay una obstrucción genérica en la rama interior. [Verificación de las tres ramas y de las cubiertas racionales](revision/verificar_optimo.py)

## Cálculos reproducibles

El verificador reproduce las dos filas de valores exactos y de cotas para A = B = 0,01, compara la raíz por radicales con la solución numérica y contrasta simbólicamente el coeficiente de cuarto orden. [Ejecutar o consultar el verificador](revision/verificar_daoi.py)

## Qué sigue abierto

Para exponentes irracionales, la evaluación del candidato interior usa la inversa monótona indicada en el artículo. Su reducción a funciones especiales específicas y la prioridad bibliográfica de la fórmula siguen abiertas.

[Versión y procedencia](VERSION.md) · [Volver al catálogo](../../README.md)
